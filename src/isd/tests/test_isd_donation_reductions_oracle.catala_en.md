> Using Isd_donation_reductions

# Tests (Oracle) — W5-ISD-04 Base liquidable de la donación: reducciones estatales del art. 20
inter vivos y competencia normativa autonómica (art. 48 de la Ley 22/2009)

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §5.2). Fuentes:

1. ISD: `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
   `ecc4d995586c21893790b4a1b83594d88cdb9b58`), art. 20: apartado 1 en las líneas 326-328,
   apartado 5 en la 364, apartado 6 en las 366-378 y apartado 7 en las 382-386.
2. Ley 22/2009: `sources/aux/2026/BOE-A-2009-20375.md` (BOE-A-2009-20375, commit
   `52f471acaaa29b4edb7a2f2d197186acfdeebf6e`), art. 48 en las líneas 1278-1296.

La interfaz que se prueba es la `catala-metadata` recongelada por el Planner, con huella
`0f94ab2c065df5f3809afdc33bd841ff1228e223955645ff29b3970325c262d0`. Frente a la huella anterior
(`440116518ce3dd42b151c099df580e8bbde3ed7c43ae3f32d41ac94e11122b34`) el *scope*
`IsdFamilyBusinessDonationReduction` gana `input donee_relationship_within_allowed_degrees content
boolean`, que es el puerto con el que el art. 20.6 deja de conceder el 95 por 100 a cualquier
donatario (ADR 031 §3.1 y §3.3). El ticket declara tres
*scope* —`IsdFamilyBusinessDonationReduction`, `IsdHistoricalHeritageDonationReduction` e
`IsdDonationTaxableBaseReductions`— más el enumerado `IsdReductionOrigin` y la estructura
`IsdDonationReduction`. Todos los escenarios se declaran con el prefijo
`Test_Oracle_Isd_Donation_Reductions_`, que es el prefijo de este ticket y de ningún otro.

## 0. Contrato de lectura y reglas de contraste

### 0.1 La cadena del art. 20 en la donación

El art. 20.1 (líneas 326-328) parte de la base imponible y aplica las reducciones «por el siguiente
orden: en primer lugar, las del Estado y, a continuación, las de las Comunidades Autónomas». El
art. 20.5 (línea 364) cierra el caso de la donación cuando la Comunidad no ha regulado reducciones
o su normativa no es aplicable al sujeto pasivo, y lo hace con dos precisiones que son las que este
fichero prueba:

- «la base liquidable coincidirá, en todo caso, con la imponible»: la base no se queda por debajo de
  cero ni se ve alterada por una lista autonómica que el llamador traiga de más;
- «salvo lo dispuesto en los siguientes apartados»: las reducciones estatales del art. 20.6 y 20.7
  siguen practicándose aunque no haya reducciones autonómicas. La única lectura posible es que
  `IsdDonationTaxableBaseReductions.taxable_base_after_state_reductions` descuente siempre las
  reducciones estatales que el llamador entregue y que `taxable_base` descuente además las
  autonómicas solo si `regional_reductions_apply`.

El art. 48.1.a) de la Ley 22/2009 (líneas 1282-1294) reparte la competencia normativa: la Comunidad
puede crear reducciones propias —que «se aplicarán con posterioridad a las establecidas por la
normativa del Estado»— y puede mejorar las estatales, en cuyo caso «la reducción mejorada
sustituirá, en esa Comunidad Autónoma, a la reducción estatal». Ese «sustituirá» es el que obliga a
que la reducción estatal sustituida deje de computar: sumar las dos sería contar dos veces la misma
reducción. Los dos casos están probados por separado en §3.

### 0.2 Entradas base de cada *scope*

Los escenarios que no dicen otra cosa parten de la misma situación: donatario dentro de los grados
del precepto (cónyuge, descendiente o adoptado: el puerto `donee_relationship_within_allowed_degrees`
en `true`, §1.0), bienes cubiertos por la exención o la protección que exige el precepto, donante que
ha dejado las funciones de dirección y donatario que mantiene lo adquirido con derecho a la exención
del Impuesto sobre el Patrimonio.

| *Scope* | Entrada | Valor base | Precepto |
| :--- | :--- | :--- | :--- |
| `IsdFamilyBusinessDonationReduction` | `donee_relationship_within_allowed_degrees` | `true` | art. 20.6, línea 366 |
| | `donated_business_acquisition_value` | `$200,000.00` | art. 20.6, línea 366 |
| | `donor_completed_age` | `70` | art. 20.6.a), línea 368 |
| | `donor_permanent_absolute_or_greater_disability` | `false` | art. 20.6.a), línea 368 |
| | `donor_ceased_director_functions_and_remuneration` | `true` | art. 20.6.b), línea 371 |
| | `donee_keeps_assets_and_wealth_tax_exemption` | `true` | art. 20.6.c), línea 374 |
| | `assets_covered_by_wealth_tax_business_exemption` | `true` | art. 20.6, línea 366 |
| `IsdHistoricalHeritageDonationReduction` | `donated_cultural_assets_value` | `$200,000.00` | art. 20.7, línea 382 |
| | `donor_completed_age` | `70` | art. 20.7 con 20.6.a) |
| | `donor_permanent_absolute_or_greater_disability` | `false` | art. 20.7 con 20.6.a) |
| | `donee_keeps_assets_and_wealth_tax_exemption` | `true` | art. 20.7 con 20.6.c) |
| | `donee_relationship_within_allowed_degrees` | `true` | art. 20.7, línea 382 |
| | `assets_covered_by_historical_heritage_protection` | `true` | art. 20.7, línea 382 |
| `IsdDonationTaxableBaseReductions` | `regional_reductions_regulated` | `true` | art. 20.5, línea 364 |
| | `regional_regulation_applicable` | `true` | art. 20.5, línea 364 |
| | `taxable_base_before_reductions` | `$200,000.00` | art. 20.1, línea 328 |
| | `state_reductions` | `[]` | art. 20.1, línea 328 |
| | `regional_reductions` | `[]` | art. 48.1.a), línea 1294 |

Cada escenario de §3 declara sus dos listas completas, porque una lista vacía y otra de un solo
elemento son las dos clases de borde que el ticket exige.

### 0.3 Los cuatro umbrales del ticket y cómo se prueban

| Umbral | Precepto | Cómo se contrasta aquí |
| :--- | :--- | :--- |
| `$0` | art. 20, línea 326: la base liquidable no puede quedar por debajo de cero | `$0.00` y `$0.01` como base imponible (§3.10 y §3.11) y como valor de adquisición (§1.11, §2.9); el suelo se prueba además con base negativa y con reducción negativa (§3.12, §3.13) |
| `95 %` | art. 20.6 y 20.7: «una reducción en la base imponible para determinar la liquidable del 95 por 100 del valor de adquisición» | importes exactos al céntimo en §1.13 y §2.10 a §2.12, elegidos múltiplos de `$0.20` para que el 95 % no tenga que redondearse |
| `65 años` | art. 20.6.a): «Que el donante tuviese sesenta y cinco o más años» | `64`, `65` y `66` años en §1.2 a §1.4 y §2.2 a §2.4; el «o» de la letra a) se prueba con `30` años e incapacidad absoluta en §1.5 y §2.5 |
| `10 años` | art. 20.6.c): «durante los diez años siguientes a la fecha de la escritura pública de donación» | no es un importe ni una entrada numérica: la permanencia entra ya depurada en `donee_keeps_assets_and_wealth_tax_exemption` y su incumplimiento se prueba apagando esa entrada (§1.8 y §2.8). Es una duda abierta del cierre |

Los tres literales de frontera de un umbral en dinero son `u - $0.01`, `u` y `u + $0.01`; para `$0`
el punto inferior sería un importe negativo, así que se prueba en `$0.00` y en `$0.01`, igual que
`scripts/check_boundaries.py` documenta.

### 0.4 Las clases de entrada del ticket

| Clase | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | `taxable_base_before_reductions = -$1,000.00` (§3.12), `state_reductions` con `reduction_amount` de `-$5,000.00` (§3.13), `donated_business_acquisition_value = -$1,000.00` (§1.16) y `donated_cultural_assets_value = -$500.00` (§2.13) |
| `empty_and_singleton_list` | `state_reductions` y `regional_reductions` vacías en §3.1, §3.10, §3.11, §3.12 y §3.14; una sola reducción estatal en §3.3 a §3.7 y §3.9; una sola autonómica en §3.2 y §3.16; dos elementos con `;` en §3.8 y §3.15 |
| `boundary_dates` | no declarada por el ticket: ninguno de los tres *scope* tiene una entrada de fecha (la de la escritura pública no está en la interfaz y la permanencia de diez años llega como booleano). No hay fecha que probar |

`zero_divisor_fields` está vacío y ningún *scope* divide: el 95 % es un producto por una constante y
no hay cociente que blindar.

### 0.5 La aritmética del 95 % y el redondeo único

El art. 20.6 y el 20.7 no dicen «el 95 por 100, redondeado»: el porcentaje se aplica una sola vez
sobre el valor de adquisición (ADR 003 §3.d, una única conversión a `money`). Todos los valores de
§1 y §2 están elegidos con céntimos múltiplos de `20`, de modo que `valor × 0,95` cae exacto en el
céntimo y el valor esperado no depende de la regla de redondeo:

| Valor de adquisición | `valor × 0,95` | Céntimos |
| ---: | ---: | :--- |
| `$200,000.00` | `$190,000.00` | 20.000.000 × 95 / 100 = 19.000.000 |
| `$333.40` | `$316.73` | 33.340 × 95 / 100 = 31.673 |
| `$12,345.60` | `$11,728.32` | 1.234.560 × 95 / 100 = 1.172.832 |
| `$45,000.00` | `$42,750.00` | 4.500.000 × 95 / 100 = 4.275.000 |
| `$88.60` | `$84.17` | 8.860 × 95 / 100 = 8.417 |
| `$0.20` | `$0.19` | 20 × 95 / 100 = 19 |
| `$1,000,000.00` | `$950,000.00` | 100.000.000 × 95 / 100 = 95.000.000 |

## 1. `IsdFamilyBusinessDonationReduction` — art. 20.6 (líneas 366-378)

### 1.0 Qué exige el precepto y qué no está en la interfaz

El art. 20.6 concede la reducción del 95 % del valor de adquisición «siempre que concurran las
condiciones siguientes»: letra a) —donante de sesenta y cinco o más años **o** en situación de
incapacidad permanente absoluta o gran invalidez—, letra b) —si venía ejerciendo funciones de
dirección, dejarlas y dejar de percibir remuneraciones desde la transmisión— y letra c) —el
donatario mantiene lo adquirido y tiene derecho a la exención del Impuesto sobre el Patrimonio
durante diez años—, más el requisito del cuerpo del precepto: que sean bienes «a los que sea de
aplicación la exención regulada en el apartado octavo del artículo 4 de la Ley 19/1991».

Los escenarios de condiciones se leen en conjunción: `conditions_met` es la conjunción de las
condiciones de las letras a) a c), más la exención del art. 4.8 de la Ley 19/1991 que el cuerpo del
precepto exige, más el parentesco del donatario, que es el **primer elemento del supuesto** y no una
condición de la enumeración (ADR 031 §3.1). `family_business_reduction_applies` la publica. Con una
sola en falso, la reducción es `$0.00`, que es lo que el último párrafo del apartado resuelve
(«deberá pagarse la parte del impuesto que se hubiere dejado de ingresar»).

El parentesco entra por `donee_relationship_within_allowed_degrees`, con el mismo nombre de campo que
el art. 20.7, porque el apartado 6 limita la reducción a las transmisiones «**en favor del cónyuge,
descendientes o adoptados**» (línea 366) y el apartado 7 repite la fórmula palabra por palabra
(línea 382). Los dieciséis escenarios de §1.1 a §1.16 lo declaran en `true`; §1.17 lo apaga y comprueba
que la reducción desaparece aunque concurran todas las letras. Que el falso positivo no se queda en
el ISD lo dice el art. 33.3.c) LIRPF tal como lo encadena ADR 012 §2: este booleano es
`assets_covered_by_article_20_6` para la ganancia del donante.

### 1.1 Situación base: el supuesto y las condiciones en verdadero

Valor `$200,000.00`, donatario cónyuge, donante de `70` años, sin incapacidad, que ha dejado las
funciones de dirección, donatario que mantiene lo adquirido y bienes cubiertos por la exención del
art. 4.8: `$200,000.00 × 0,95 = $190,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Base_Conditions_Met:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Base_Conditions_Met:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $190,000.00
```

### 1.2 Frontera de la letra a) por debajo: 64 años

«sesenta y cinco o más años» deja fuera al donante que todavía no los ha cumplido. `64` es `65 - 1`
años y no admite la reducción: `applies = false`, reducción `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Age_64:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Age_64:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

### 1.3 El umbral exacto: 65 años

La edad del umbral entra en la reducción: «sesenta y cinco **o más** años» es `completed_age >= 65`,
de modo que `65` ya concurre y la reducción vuelve a ser `$190,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Age_65:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Age_65:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $190,000.00
```

### 1.4 Frontera de la letra a) por encima: 66 años

`66` es `65 + 1` años: por encima del umbral la condición se cumple igual y el importe no cambia.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Age_66:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Age_66:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $190,000.00
```

### 1.5 El «o» de la letra a): 30 años con incapacidad permanente absoluta

La letra a) une la edad y la incapacidad con una disyuntiva: «sesenta y cinco o más años **o** se
encontrase en situación de incapacidad permanente, en grado de absoluta o gran invalidez». Un
donante de `30` años con incapacidad permanente absoluta concurre por la segunda rama.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Age_30_Absolute_Disability:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Age_30_Absolute_Disability:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 30
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $190,000.00
```

### 1.6 Frontera de la letra a) por debajo con la segunda rama en falso

`64` años sin incapacidad: ni la edad ni la incapacidad concurren, así que el «o» de la letra a)
queda en falso y la reducción es `$0.00`. Es la otra mitad de la frontera de 65 años.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Age_64_No_Disability:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Age_64_No_Disability:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

### 1.7 Letra b): el donante sigue en las funciones de dirección

«Que, si el donante viniere ejerciendo funciones de dirección, dejara de ejercer y de percibir
remuneraciones … desde el momento de la transmisión». Con `false` en esa entrada la letra b) no se
cumple y no hay reducción, aunque el donante tenga 70 años y todo lo demás esté en orden.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Director_Functions_Kept:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Director_Functions_Kept:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

### 1.8 Letra c): el donatario no mantiene lo adquirido (los diez años)

La letra c) exige mantener lo adquirido «durante los diez años siguientes a la fecha de la escritura
pública de donación, salvo que falleciera dentro de este plazo». El período no es una entrada
numérica: llega ya depurado en `donee_keeps_assets_and_wealth_tax_exemption`, y su incumplimiento se
prueba apagándola.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Donee_Fails_Maintenance:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Donee_Fails_Maintenance:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals false
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

### 1.9 Bienes fuera de la exención del art. 4.8 de la Ley 19/1991

El cuerpo del art. 20.6 solo alcanza a los bienes «a los que sea de aplicación la exención regulada
en el apartado octavo del artículo 4 de la Ley 19/1991». Con esa entrada en `false` no hay
reducción, aunque concurran las tres letras.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Assets_Outside_Article_4_8:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Assets_Outside_Article_4_8:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals false
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

### 1.10 Las condiciones de las letras a) a c) y la exención en falso a la vez

Donante de `50` años sin incapacidad, que sigue dirigiendo, donatario que no mantiene y bienes fuera
de la exención: sigue sin haber reducción. Ninguna condición se compensa con otra. El parentesco se
deja en `true` a propósito, para que el falso venga de las letras y del art. 4.8 y no del supuesto.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_All_Conditions_Fail:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_All_Conditions_Fail:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 50
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals false
  definition result.assets_covered_by_wealth_tax_business_exemption equals false
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

### 1.11 Frontera inferior del 95 %: valor de adquisición de $0.00

`$0.00 × 0,95 = $0.00`. La concurrencia de las condiciones no cambia el importe: la reducción es la
del 95 % del valor, y el 95 % de cero es cero.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Value_Zero:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Value_Zero:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $0.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $0.00
```

### 1.12 Valor de adquisición de $0.20: el 95 % en el primer céntimo exacto

`$0.20 × 0,95 = $0.19`, cálculo exacto en céntimos enteros (`20 × 95 / 100 = 19`). Es el importe
más pequeño con el que el 95 % deja de ser cero.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Value_0_20:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Value_0_20:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $0.20
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $0.19
```

### 1.13 Valor de $333.40: el 95 % con céntimos que no son cero

`$333.40 × 0,95 = $316.73` (`33.340 × 95 / 100 = 31.673`). El valor esperado descarta dos errores a
la vez: quedarse en `$316.72` por truncar el producto y redondear a `$316.74`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Value_333_40:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Value_333_40:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $333.40
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $316.73
```

### 1.14 Valor de $12,345.60: el 95 % sobre seis cifras

`$12,345.60 × 0,95 = $11,728.32` (`1.234.560 × 95 / 100 = 1.172.832`). Sin arrastre de céntimos y
sin dos productos encadenados sobre `money` (ADR 003 §3.d).

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Value_12345_60:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Value_12345_60:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $12,345.60
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $11,728.32
```

### 1.15 Valor de $1,000,000.00: el 95 % sobre siete cifras

`$1,000,000.00 × 0,95 = $950,000.00`. El 5 % que no se reduce son `$50,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Value_1000000:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Value_1000000:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $1,000,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $950,000.00
```

### 1.16 Valor de adquisición negativo (clase `negative_money`)

Un valor de adquisición de `-$1,000.00` no es una magnitud que el art. 9 del ISD pueda producir, pero
la reducción es una deducción y el suelo `$0` de ADR 003 §4.1 se aplica a toda deducción: el importe
no puede volverse negativo para engordar la base. La reducción es `$0.00` y la aplicabilidad no
cambia, porque las condiciones no dependen del valor.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Value_Negative:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Value_Negative:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals -$1,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $0.00
```

### 1.17 El supuesto del apartado 6: donatario fuera de los grados del precepto

El art. 20.6 no concede la reducción a cualquier donatario: la concede «en los casos de transmisión
de participaciones "ínter vivos", **en favor del cónyuge, descendientes o adoptados**» (línea 366).
El parentesco está en la oración principal y no en la enumeración de condiciones, así que falla el
supuesto y no una letra: con todas las condiciones de a) a c) en verdadero, con la exención del
art. 4.8 acreditada y con `donee_relationship_within_allowed_degrees` en `false`,
`family_business_reduction_applies` es `false` y la reducción `$0.00`.

El cálculo a mano de lo que se deja de conceder: `$200,000.00 × 0,95 = $190,000.00` de reducción y
`$10,000.00` de base que no se minoran. Es el caso que ADR 031 §3.3 pide y el que la interfaz
anterior, sin este puerto, no podía expresar: el escenario se distingue de §1.1 únicamente en el
parentesco, de modo que un módulo que no lo incorpore a la conjunción devuelve `true` y
`$190,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Family_Relationship_Outside_Degrees:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Family_Relationship_Outside_Degrees:
  definition result.donee_relationship_within_allowed_degrees equals false
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

## 2. `IsdHistoricalHeritageDonationReduction` — art. 20.7 (líneas 382-386)

### 2.0 Qué remite el apartado 7 y qué no

El art. 20.7 concede «la misma reducción en la base imponible regulada en el apartado anterior» —es
decir, el 95 % del valor— «y con las condiciones señaladas en sus letras a) y c)» a las donaciones
«a favor del cónyuge, descendientes o adoptados» de los bienes de los apartados uno, dos y tres del
art. 4 de la Ley 19/1991 «en cuanto integrantes del Patrimonio Histórico Español o del Patrimonio
Histórico o Cultural de las Comunidades Autónomas».

Hay dos lecturas que este fichero fija y que no son intercambiables:

- La remisión es **solo** a las letras a) y c): la letra b) —el cese en las funciones de dirección—
  no se exige aquí, y por eso el *scope* no tiene esa entrada. Ningún escenario de §2 puede fallar
  por ella.
- Sí se exige la letra c) entera, con sus dos ramas: el deber de mantenimiento y el derecho a la
  exención del Impuesto sobre el Patrimonio durante los diez años siguientes, más el último párrafo
  del apartado 7, que tiene por cumplido el deber cuando el donatario dona los bienes «de forma
  pura, simple e irrevocable» al Estado o a las demás Administraciones públicas.

### 2.1 Situación base: las cuatro condiciones en verdadero

Valor `$200,000.00`, donante de `70` años sin incapacidad, donatario con parentesco y permanencia y
bienes protegidos: `$200,000.00 × 0,95 = $190,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Base_Conditions_Met:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Base_Conditions_Met:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $190,000.00
```

### 2.2 Frontera de la letra a) por debajo: 64 años

`64` años sin incapacidad: la letra a), remitida por el apartado 7, no concurre y la reducción es
`$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Age_64:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Age_64:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = false
  assertion result.historical_heritage_reduction = $0.00
```

### 2.3 El umbral exacto: 65 años

El apartado 7 remite a la letra a) del 20.6 y el umbral es el mismo: «sesenta y cinco o más años»
se cumple en `65`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Age_65:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Age_65:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $190,000.00
```

### 2.4 Frontera de la letra a) por encima: 66 años

`66` años: por encima del umbral la letra a) se cumple y el importe no cambia.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Age_66:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Age_66:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $190,000.00
```

### 2.5 El «o» de la letra a) remitida: 30 años con incapacidad permanente absoluta

La letra a) del 20.6, a la que remite el apartado 7, dice «sesenta y cinco o más años **o** … gran
invalidez». Un donante de `30` años con incapacidad permanente absoluta concurre por la segunda
rama y la reducción es del 95 %.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Age_30_Absolute_Disability:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Age_30_Absolute_Disability:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 30
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $190,000.00
```

### 2.6 Donatario fuera de los grados del precepto

El apartado 7 limita la reducción a las donaciones «a favor del cónyuge, descendientes o adoptados».
Con `donee_relationship_within_allowed_degrees` en `false` la donación no entra en el supuesto,
aunque el bien sea patrimonio histórico y el donante tenga 70 años.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Relationship_Outside_Degrees:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Relationship_Outside_Degrees:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals false
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = false
  assertion result.historical_heritage_reduction = $0.00
```

### 2.7 Bienes fuera de los apartados 1 a 3 del art. 4 de la Ley 19/1991

El apartado 7 solo alcanza a «los bienes comprendidos en los apartados uno, dos y tres del artículo 4
de la Ley 19/1991 … en cuanto integrantes del Patrimonio Histórico Español o del Patrimonio Histórico
o Cultural de las Comunidades Autónomas». Sin esa cobertura no hay reducción.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Assets_Not_Protected:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Assets_Not_Protected:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals false
  assertion result.historical_heritage_reduction_applies = false
  assertion result.historical_heritage_reduction = $0.00
```

### 2.8 Letra c) remitida: el donatario no mantiene lo adquirido (los diez años)

El apartado 7 remite a la letra c) del 20.6, que exige mantener lo adquirido y tener derecho a la
exención del Impuesto sobre el Patrimonio «durante los diez años siguientes a la fecha de la
escritura pública de donación». El período llega depurado en la entrada y su incumplimiento se
prueba apagándola.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Donee_Fails_Maintenance:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Donee_Fails_Maintenance:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals false
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = false
  assertion result.historical_heritage_reduction = $0.00
```

### 2.9 Frontera inferior del 95 %: valor de $0.00

`$0.00 × 0,95 = $0.00`. La concurrencia de las cuatro condiciones no cambia el importe.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Value_Zero:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Value_Zero:
  definition result.donated_cultural_assets_value equals $0.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $0.00
```

### 2.10 Valor de $333.40: el 95 % de la misma cifra que en §1.13

`$333.40 × 0,95 = $316.73` (`33.340 × 95 / 100 = 31.673`). Los dos apartados aplican el mismo
porcentaje sobre la misma cifra, así que el valor esperado es idéntico: es la comprobación de que el
apartado 7 no introduce un tipo distinto.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Value_333_40:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Value_333_40:
  definition result.donated_cultural_assets_value equals $333.40
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $316.73
```

### 2.11 Valor de $45,000.00: el 95 % en un bien cultural

`$45,000.00 × 0,95 = $42,750.00` (`4.500.000 × 95 / 100 = 4.275.000`). El 5 % restante son
`$2,250.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Value_45000:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Value_45000:
  definition result.donated_cultural_assets_value equals $45,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $42,750.00
```

### 2.12 Valor de $88.60: el 95 % con los dos últimos céntimos no nulos

`$88.60 × 0,95 = $84.17` (`8.860 × 95 / 100 = 8.417`). Un truncado en unidades daría `$84.00` y un
redondeo de dos veces daría `$84.18`; los dos quedan descartados.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Value_88_60:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Value_88_60:
  definition result.donated_cultural_assets_value equals $88.60
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $84.17
```

### 2.13 Valor de adquisición negativo (clase `negative_money`)

`-$500.00 × 0,95 = -$475.00`, que no puede ser una reducción: el suelo `$0` de ADR 003 §4.1 se
aplica a la deducción y el importe esperado es `$0.00`, con la aplicabilidad intacta.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Heritage_Value_Negative:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Oracle_Isd_Donation_Reductions_Heritage_Value_Negative:
  definition result.donated_cultural_assets_value equals -$500.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $0.00
```

## 3. `IsdDonationTaxableBaseReductions` — arts. 20.1 y 20.5 ISD y art. 48.1.a) de la Ley 22/2009

### 3.0 El cálculo que se deduce del texto

Con la nomenclatura de la interfaz congelada, el texto legal deja una única cadena:

1. `state_reductions_total` es la suma de los `reduction_amount` de `state_reductions`, **cada
   sumando acotado en `$0` por separado** (ADR 003 §4.1): una reducción negativa no engorda la base.
2. `replaced_state_reductions_total` es la suma de los `replaced_state_reduction_amount` presentes
   en `regional_reductions`, porque el art. 48.1.a) dice que «la reducción mejorada sustituirá … a
   la reducción estatal».
3. `state_reductions_applied = max($0, state_reductions_total - replaced_state_reductions_total)`.
4. `taxable_base_after_state_reductions = max($0, taxable_base_before_reductions -
   state_reductions_applied)`: el art. 20.5 permite reducir siempre las estatales, porque las salva
   con «salvo lo dispuesto en los siguientes apartados».
5. `regional_reductions_apply` es la conjunción de `regional_reductions_regulated` y
   `regional_regulation_applicable`: el art. 20.5 excluye las autonómicas cuando la Comunidad «no
   hubiese regulado las reducciones» **o** «no resultase aplicable a los sujetos pasivos la
   normativa propia de la Comunidad».
6. `regional_reductions_applied` es la suma de los `reduction_amount` autonómicos, cada sumando
   acotado en `$0`, y `$0.00` cuando `regional_reductions_apply` es falso.
7. `taxable_base = max($0, taxable_base_after_state_reductions - regional_reductions_applied)`.

El artículo no permite que la base liquidable resulte negativa en ningún paso: el apartado 5 dice
que «coincidirá, en todo caso, con la imponible» y una base liquidable negativa no es una magnitud
del tributo. El suelo se aplica en los dos escalones, no solo en el último.

### 3.1 Listas vacías: sin reducciones, la base no se mueve

Base imponible `$100,000.00`, las dos listas vacías, con la Comunidad habiendo regulado y siendo su
normativa aplicable. Evidencia de la clase `empty_and_singleton_list` por el extremo vacío.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_Empty_Lists:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_Empty_Lists:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $100,000.00
  assertion result.taxable_base = $100,000.00
```

### 3.2 Una sola reducción propia autonómica (lista de un elemento)

Base `$100,000.00`, sin reducciones estatales y una reducción propia de `$10,000.00`. El art.
48.1.a) la aplica «con posterioridad a las establecidas por la normativa del Estado», que aquí no
hay: `$100,000.00 - $10,000.00 = $90,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_Regional_Own_Single:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_Regional_Own_Single:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals []
  definition result.regional_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $10,000.00 -- reduction_origin: RegionalOwn -- replaced_state_reduction_amount: Absent }]
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $100,000.00
  assertion result.taxable_base = $90,000.00
```

### 3.3 Una sola reducción estatal del 95 % (lista de un elemento)

Base `$200,000.00` y la reducción del art. 20.6 por el 95 % del mismo valor, `$190,000.00`. Quedan
`$10,000.00` de base liquidable y no hay nada que descontar en el escalón autonómico.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_State_Only_Single:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_State_Only_Single:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $200,000.00
  definition result.state_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $190,000.00 -- reduction_origin: State -- replaced_state_reduction_amount: Absent }]
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $10,000.00
  assertion result.taxable_base = $10,000.00
```

### 3.4 La Comunidad no ha regulado reducciones (art. 20.5, primera hipótesis)

`regional_reductions_regulated` en `false`: el art. 20.5 manda que la base liquidable coincida con
la imponible «salvo lo dispuesto en los siguientes apartados». La reducción estatal del 20.6 es uno
de esos apartados siguientes, así que se practica igual: `$200,000.00 - $190,000.00 = $10,000.00`.
Lo que no se practica es la reducción autonómica, y aquí no hay ninguna.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_Not_Regulated:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_Not_Regulated:
  definition result.regional_reductions_regulated equals false
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $200,000.00
  definition result.state_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $190,000.00 -- reduction_origin: State -- replaced_state_reduction_amount: Absent }]
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = false
  assertion result.taxable_base_after_state_reductions = $10,000.00
  assertion result.taxable_base = $10,000.00
```

### 3.5 La normativa autonómica no es aplicable al sujeto pasivo (art. 20.5, segunda hipótesis)

`regional_reductions_regulated` en `true` y `regional_regulation_applicable` en `false`: la segunda
hipótesis del art. 20.5 produce el mismo efecto que la primera. La base liquidable es
`$200,000.00 - $190,000.00 = $10,000.00` y `regional_reductions_apply` cae a `false`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_Regulation_Not_Applicable:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_Regulation_Not_Applicable:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals false
  definition result.taxable_base_before_reductions equals $200,000.00
  definition result.state_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $190,000.00 -- reduction_origin: State -- replaced_state_reduction_amount: Absent }]
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = false
  assertion result.taxable_base_after_state_reductions = $10,000.00
  assertion result.taxable_base = $10,000.00
```

### 3.6 Una lista autonómica con la normativa no regulada: prevalece el art. 20.5

El caso de una lista autonómica que el llamador trae de más. El art. 20.5 dice que, si la Comunidad
«no hubiese regulado las reducciones», «la base liquidable coincidirá, en todo caso, con la
imponible» descontadas las reducciones de los apartados siguientes. La reducción autonómica de
`$5,000.00` no se practica: la base liquidable es `$10,000.00` y no `$5,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_Not_Regulated_With_List:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_Not_Regulated_With_List:
  definition result.regional_reductions_regulated equals false
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $200,000.00
  definition result.state_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $190,000.00 -- reduction_origin: State -- replaced_state_reduction_amount: Absent }]
  definition result.regional_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $5,000.00 -- reduction_origin: RegionalOwn -- replaced_state_reduction_amount: Absent }]
  assertion result.regional_reductions_apply = false
  assertion result.taxable_base_after_state_reductions = $10,000.00
  assertion result.taxable_base = $10,000.00
```

### 3.7 La mejora autonómica sustituye a la reducción estatal (art. 48.1.a)

Base `$200,000.00`; reducción estatal del 95 % (`$190,000.00`) y una mejora autonómica del 99 %
(`$198,000.00`) que declara sustituirla. Por el «sustituirá» del art. 48.1.a) la estatal deja de
computar: `state_reductions_applied = $190,000.00 - $190,000.00 = $0.00`, la base tras las estatales
se queda en `$200,000.00` y la liquidable es `$200,000.00 - $198,000.00 = $2,000.00`.

Si el módulo sumase las dos —el error que este escenario detecta— el resultado sería `$0.00` por el
suelo, no `$2,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_Improvement_Replaces_State:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_Improvement_Replaces_State:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $200,000.00
  definition result.state_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $190,000.00 -- reduction_origin: State -- replaced_state_reduction_amount: Absent }]
  definition result.regional_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $198,000.00 -- reduction_origin: RegionalImprovementOfStateReduction -- replaced_state_reduction_amount: Present content $190,000.00 }]
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $200,000.00
  assertion result.taxable_base = $2,000.00
```

### 3.8 Dos reducciones estatales (lista de dos elementos)

Base `$100,000.00` con dos reducciones estatales de `$1,000.00` y `$2,000.00`: el art. 20.1 las
practica sobre la base imponible y la suma es `$3,000.00`, así que la liquidable es `$97,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_Two_State_Reductions:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_Two_State_Reductions:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $1,000.00 -- reduction_origin: State -- replaced_state_reduction_amount: Absent }; Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $2,000.00 -- reduction_origin: State -- replaced_state_reduction_amount: Absent }]
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $97,000.00
  assertion result.taxable_base = $97,000.00
```

### 3.9 El suelo `$0` con la reducción estatal por encima de la base

Base `$100,000.00` y una reducción estatal de `$190,000.00`: el exceso no puede volver negativa la
base liquidable ni generar un crédito contra la cuota. Las dos salidas se quedan en `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_State_Exceeds_Base:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_State_Exceeds_Base:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $190,000.00 -- reduction_origin: State -- replaced_state_reduction_amount: Absent }]
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $0.00
  assertion result.taxable_base = $0.00
```

### 3.10 Una base imponible de $0.00 (frontera inferior del umbral `$0`)

`$0.00` de base imponible con las dos listas vacías: las tres salidas son cero. Es el ancla inferior
del umbral `$0` del ticket.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_Zero:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_Zero:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $0.00
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $0.00
  assertion result.taxable_base = $0.00
```

### 3.11 Una base imponible de $0.01 (el céntimo por encima del umbral `$0`)

`$0.01` de base imponible sin reducciones: la base liquidable es `$0.01`. El céntimo sobrevive
entero, así que el suelo no se implementa truncando a unidades (ADR 003 §3.e).

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_One_Cent:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_One_Cent:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $0.01
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $0.01
  assertion result.taxable_base = $0.01
```

### 3.12 Base imponible negativa (clase `negative_money`)

`-$1,000.00` de base imponible con las dos listas vacías: el suelo deja las dos salidas en `$0.00`
antes de aplicar reducción alguna.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_Negative:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_Negative:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals -$1,000.00
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $0.00
  assertion result.taxable_base = $0.00
```

### 3.13 Una reducción estatal negativa (clase `negative_money` sobre la lista)

Una `reduction_amount` de `-$5,000.00` no puede aumentar la base. ADR 003 §4.1 acota cada sumando en
`$0` por separado, así que la reducción practicada es `$0.00` y la base liquidable sigue en
`$100,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_Negative_State_Reduction:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_Negative_State_Reduction:
  definition result.regional_reductions_regulated equals false
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: -$5,000.00 -- reduction_origin: State -- replaced_state_reduction_amount: Absent }]
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = false
  assertion result.taxable_base_after_state_reductions = $100,000.00
  assertion result.taxable_base = $100,000.00
```

### 3.14 La reducción estatal deja la base en un céntimo

Base `$190,000.01` y reducción estatal de `$190,000.00`: la base tras las estatales es `$0.01` y
sobrevive al segundo escalón sin reducciones autonómicas. Es el céntimo de la frontera `$0` medido
sobre la salida intermedia.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_After_State_One_Cent:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_After_State_One_Cent:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $190,000.01
  definition result.state_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $190,000.00 -- reduction_origin: State -- replaced_state_reduction_amount: Absent }]
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $0.01
  assertion result.taxable_base = $0.01
```

### 3.15 Orden del art. 20.1: primero el Estado después la Comunidad

Base `$200,000.00`, reducción estatal del 95 % (`$190,000.00`) y dos reducciones propias de
`$4,000.00` y `$2,000.00`. El Estado deja `$10,000.00` y la Comunidad descuenta `$6,000.00`:
`$10,000.00 - $6,000.00 = $4,000.00`. Sirve además de segunda evidencia de lista con dos elementos
en la lista autonómica.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_State_Then_Regional:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_State_Then_Regional:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $200,000.00
  definition result.state_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $190,000.00 -- reduction_origin: State -- replaced_state_reduction_amount: Absent }]
  definition result.regional_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $4,000.00 -- reduction_origin: RegionalOwn -- replaced_state_reduction_amount: Absent }; Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $2,000.00 -- reduction_origin: RegionalOwn -- replaced_state_reduction_amount: Absent }]
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $10,000.00
  assertion result.taxable_base = $4,000.00
```

### 3.16 El escalón autonómico no puede llevar la base por debajo de cero

Base `$10,000.00`, reducción estatal de `$25,000.00` y reducción autonómica de `$5,000.00`: la
primera ya agota la base, así que las dos salidas se quedan en `$0.00`. El suelo de la salida
intermedia evita que el exceso de la reducción estatal se compense con la autonómica.

```catala
#[test]
declaration scope Test_Oracle_Isd_Donation_Reductions_Base_Regional_Cannot_Go_Below_Zero:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Oracle_Isd_Donation_Reductions_Base_Regional_Cannot_Go_Below_Zero:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $10,000.00
  definition result.state_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $25,000.00 -- reduction_origin: State -- replaced_state_reduction_amount: Absent }]
  definition result.regional_reductions equals [Isd_donation_reductions.IsdDonationReduction { -- reduction_amount: $5,000.00 -- reduction_origin: RegionalOwn -- replaced_state_reduction_amount: Absent }]
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $0.00
  assertion result.taxable_base = $0.00
```

## 4. Cadena de excepciones y prevalencias

La `catala-metadata` congelada **no declara ningún `label`**: los tres *scope* del ticket no modelan
una excepción con nombre propio. Las prevalencias que el texto legal impone son, en cambio,
observables y se prueban por comportamiento, que es la forma que `AGENTS.md` §1.2 admite cuando la
excepción no necesita etiqueta:

| Prevalencia | Texto | Dónde se prueba |
| :--- | :--- | :--- |
| El apartado 5 se impone a la lista autonómica del llamador | «la base liquidable coincidirá, en todo caso, con la imponible, salvo lo dispuesto en los siguientes apartados» (art. 20.5, línea 364) | §3.6: la reducción autonómica no se practica y las estatales sí |
| Los apartados 6 y 7 salvan la regla del apartado 5 | «salvo lo dispuesto en los siguientes apartados» (art. 20.5, línea 364) | §3.4 y §3.5: sin reducciones autonómicas, la estatal del 20.6 se practica igual |
| La mejora autonómica sustituye, no suma | «la reducción mejorada sustituirá, en esa Comunidad Autónoma, a la reducción estatal» (art. 48.1.a, línea 1294) | §3.7 |
| Las reducciones propias se aplican después de las estatales | «se aplicarán con posterioridad a las establecidas por la normativa del Estado» (art. 48.1.a, línea 1294) | §3.15 |

Ninguna de esas prevalencias se resuelve con una condición negativa sobre otra entrada: son el orden
de aplicación que el propio texto fija.

## 5. Lo que el texto ordena y la interfaz no puede probar

- **Los intereses de demora del incumplimiento.** El último párrafo del art. 20.6 (línea 378) y el
  tercero del art. 20.7 (línea 386) mandan pagar «la parte del impuesto que se hubiere dejado de
  ingresar … y los intereses de demora». No son un importe del tributo: ningún *scope* los calcula y
  este fichero no los prueba.
- **La donación al Estado o a las Administraciones públicas del párrafo segundo del art. 20.7**
  (línea 384) no es una reducción distinta: es una forma de tener por cumplido el deber de
  mantenimiento de la letra c), y entra por `donee_keeps_assets_and_wealth_tax_exemption`.
- **La exención del art. 4.8 y los bienes de los apartados 1 a 3 del art. 4 de la Ley 19/1991** no
  están fijados en `sources/`: entran como hechos acreditados del llamador
  (`assets_covered_by_wealth_tax_business_exemption` y
  `assets_covered_by_historical_heritage_protection`), igual que el Planner dejó cerrado en su
  informe de cierre.
- **Los diez años de permanencia** no son una entrada numérica: ver la duda del cierre.

## 6. Resumen de escenarios

| Sección | Escenarios | Qué fija |
| :--- | ---: | :--- |
| §1 art. 20.6 | 17 | el supuesto (parentesco y exención del art. 4.8) y las condiciones de a) a c) en conjunción, frontera de 65 años en 64 / 65 / 66, el «o» de la incapacidad, el 95 % exacto en seis importes, el suelo `$0` y el caso con parentesco en falso (§1.17) |
| §2 art. 20.7 | 13 | solo las letras a) y c), el parentesco y la protección, la misma frontera de 65 años y el mismo 95 % |
| §3 arts. 20.1, 20.5 y 48.1.a) | 16 | orden Estado y después Comunidad, sustitución de la mejora, las dos hipótesis del apartado 5, listas vacías y de uno y dos elementos, suelo en los dos escalones, base y reducción negativas, frontera `$0` y `$0.01` |
| **Total** | **46** | |
