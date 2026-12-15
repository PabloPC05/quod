> Using Galicia_isd_new_business_and_fire_reductions

# Tests (Oracle) — W5-ISD-GA-04 Reducción gallega del 95 % con límite por creación de empresa y del 100 % por los incendios forestales de 2025

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §5.2). Fuentes:

1. Decreto Legislativo 1/2011 de Galicia: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md`
   (BOE-A-2011-18161, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`), art. 8.Ocho
   (líneas 1040-1066) y art. 8.Diez (líneas 1088-1110).
2. Ley 29/1987 del ISD: `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
   `ecc4d995586c21893790b4a1b83594d88cdb9b58`), art. 20.6 (líneas 366-378), que es la reducción
   estatal a la que la gallega sustituye.
3. Ley 5/2025, de 23 de diciembre, que añade el apartado Diez: nota de redacción de
   `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1112`.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`3ea161ace76ae3d8ae296fef0cc80c3ca4cda0b115d2d748a04b0722292d72a5`. Los dos *scopes* del ticket
son `GaliciaIsdNewBusinessReduction` —once entradas, dos internas y dos salidas— y
`GaliciaIsdWildfireRepairReduction` —ocho entradas, tres internas y dos salidas—, y todos los
escenarios de este fichero se declaran con el prefijo `Test_Oracle_Galicia_Isd_GA04_`, que es el
prefijo de este ticket y de ningún otro.

## 0. Contrato de lectura del art. 8.Ocho y del art. 8.Diez

### 0.1 Tabla de umbrales del ticket y precepto que los fija

| Umbral | Precepto | Condición literal del BOE | Lectura (ADR 003 §1.1 y §1.2) |
| :--- | :--- | :--- | :--- |
| $0 | art. 8.Ocho.1 y 8.Diez | «una reducción del 95 % de la base imponible», «una reducción del 100 %» | Suelo: la reducción nunca es negativa (ADR 003 §4.1) |
| $30,000.00 | art. 8.Ocho.2.a) | «**no podrá ser superior** a 30.000 euros» | `<= $30,000.00` |
| $118,750.00 | art. 8.Ocho.1 | «con **un límite** de 118.750 euros» | Tope de la reducción, no de la base |
| $237,500.00 | art. 8.Ocho.1 | «un grado de discapacidad **igual o superior al 33 %**, el límite será de 237.500 euros» | El 33 % sustituye el tope |
| $250,000.00 | art. 8.Diez.a) y 8.Ocho.2.a) | «**no podrá exceder** los 250.000 euros»; «**no podrá superar** el importe de 250.000 euros, excluida su vivienda habitual» | `<= $250,000.00` en los dos |
| $4,000.00 | art. 8.Diez.f) | «en aquellos supuestos en los que el valor de lo donado … **exceda** los 4.000 euros» | `> $4,000.00`; la forma es hecho del llamador |
| $402,678.11 | art. 8.Diez.b) | «El patrimonio previo del contribuyente **no podrá exceder** los 402.678,11 euros» | `<= $402,678.11` |
| 95 % | art. 8.Ocho.1 | «una reducción del 95 % de la base imponible» | Producto único sobre `money` |
| 100 % | art. 8.Diez, párrafo primero | «una reducción del 100 %» | Sin producto: el importe donado |
| 33 % | art. 8.Ocho.1 | «grado de discapacidad igual o superior al 33 %» | Llega depurado en una entrada booleana |
| 6 meses | art. 8.Ocho.2.c) | «debe producirse en el plazo de seis meses, a contar desde la fecha de formalización de la donación» | Hecho del llamador |
| 12 meses | art. 8.Diez.g) | «En el plazo máximo de doce meses desde la adquisición» | Hecho del llamador |
| 4 años | art. 8.Ocho.2.d) y e) | «debe encontrarse ubicado en Galicia y mantenerse durante los cuatro años siguientes» … «En este periodo de cuatro años se deberán formalizar y mantener un contrato laboral» | Tres hechos del llamador |
| 2025-07-28 | art. 8.Diez, párrafo segundo | «realizados **entre el 28 de julio de 2025** y el 30 de junio de 2026, **ambos inclusive**» | Primer día incluido |
| 2026-06-30 | art. 8.Diez, párrafo segundo | «y el 30 de junio de 2026, ambos inclusive» | Último día incluido |

Los umbrales en dinero se prueban en `u - $0.01`, `u` y `u + $0.01`, y el suelo `$0` en `$0.00` y
`$0.01`. Los umbrales en años, meses y porcentajes no son cálculos del *scope*: llegan como hecho del
llamador (`donee_disability_degree_at_least_33`,
`business_constituted_or_acquired_within_six_months`,
`goods_destined_to_repair_within_twelve_months`, `management_centre_kept_four_years`,
`employment_contract_maintained_four_years`) y aquí se prueban sus dos valores, que es la única
observación posible de esas fronteras.

### 0.2 Fórmula que el texto sostiene, y de dónde sale cada tope

El art. 8.Ocho.1 establece «una reducción del 95 % de la base imponible» y le pone «un límite»; el
párrafo segundo añade que «Este límite es único y se aplica tanto en el caso de una sola donación
como en el caso de donaciones sucesivas». El límite lo es de la **reducción**, no de la base: 118.750
euros (o 237.500) es lo máximo que se resta, y el exceso no genera reducción ni se prorratea. Con
donaciones previas a la misma donataria, la reducción ya aplicada es el 95 % de aquellas, de modo que

    reducción = min(95 % × donación actual, límite − 95 % × donaciones previas)

con el margen acotado en `$0` (ADR 003 §4.1). El art. 8.Diez no tiene porcentaje que aplicar —es del
100 %— y sí tres topes: el importe donado, el daño no cubierto del art. 8.Diez.c) —«la cantidad
objeto de reducción para cada bien no podrá ser superior a la diferencia entre el daño sufrido y las
cantidades recibidas por ayudas o coberturas de seguro»— y la base máxima del art. 8.Diez.a). De ahí

    reducción = min(donado, max($0, daño − ayudas y seguros), max($0, 250.000 − reducciones previas))

Ninguno de los dos *scopes* divide ni encadena productos: el 95 % es un producto único sobre `money`
y el resto son comparaciones de importes (ADR 003 §3.d; ADR 012 §11.1 y §11.2). Los importes de este
fichero se han elegido con céntimos múltiplos de veinte en la base del 95 % para que el producto sea
exacto y el valor esperado no dependa del modo de redondeo; donde el céntimo no es exacto se dice en
el texto del escenario.

### 0.3 Situación base de cada *scope*

| Entrada del art. 8.Ocho | Valor base | Precepto |
| :--- | :--- | :--- |
| `donation_amount` | `$10,000.00` | art. 8.Ocho.1 |
| `donee_disability_degree_at_least_33` | `false` | art. 8.Ocho.1, párrafo primero |
| `previous_donations_to_same_donee_amount` | `$0.00` | art. 8.Ocho.1, párrafo segundo |
| `donee_income_tax_base_minus_allowance` | `$0.00` | art. 8.Ocho.2.a) |
| `donee_net_wealth_excluding_habitual_home` | `$0.00` | art. 8.Ocho.2.a) |
| `acceptance_formalized_in_public_deed_with_purpose` | `true` | art. 8.Ocho.2.b) |
| `business_constituted_or_acquired_within_six_months` | `true` | art. 8.Ocho.2.c) |
| `management_centre_or_tax_domicile_in_galicia` | `true` | art. 8.Ocho.2.d) |
| `management_centre_kept_four_years` | `true` | art. 8.Ocho.2.d) |
| `employment_contract_maintained_four_years` | `true` | art. 8.Ocho.2.e) |
| `activity_and_investment_level_maintained` | `true` | art. 8.Ocho.2.f) |

| Entrada del art. 8.Diez | Valor base | Precepto |
| :--- | :--- | :--- |
| `donation_date` | `2025-09-15` | art. 8.Diez, párrafo segundo |
| `donated_amount` | `$10,000.00` | art. 8.Diez, párrafo primero |
| `previous_reductions_to_same_taxpayer_amount` | `$0.00` | art. 8.Diez.a) |
| `donee_previous_wealth` | `$0.00` | art. 8.Diez.b) |
| `suffered_damage_amount` | `$50,000.00` | art. 8.Diez.c) |
| `public_aid_and_insurance_received` | `$0.00` | art. 8.Diez.c) |
| `acquisition_formalized_in_public_deed` | `true` | art. 8.Diez.f) |
| `goods_destined_to_repair_within_twelve_months` | `true` | art. 8.Diez.g) |

La situación base espera `new_business_reduction = $9,500.00` con
`new_business_reduction_applies = true` (95 % de 10.000,00, muy por debajo del tope) y
`wildfire_repair_reduction = $10,000.00` con `wildfire_repair_reduction_applies = true` (100 % del
importe donado, daño no cubierto de 50.000,00 y base máxima libre).

### 0.4 Lo que este ticket no puede observar, y por qué no se inventa

- **El art. 8.Diez.f) mezcla un umbral con una regla de forma.** «La adquisición deberá efectuarse en
  documento público … en aquellos supuestos en los que el valor de lo donado … exceda los 4.000
  euros»: la escritura solo se exige por encima de 4.000 euros, pero la `catala-metadata` congelada
  reduce la letra a un booleano (`acquisition_formalized_in_public_deed`) porque la forma del
  documento es hecho acreditado del llamador. Los tres literales de la frontera ($3,999.99,
  $4,000.00 y $4,000.01) se prueban en §15 con la escritura formalizada, de modo que las dos lecturas
  dan el mismo resultado y la frontera queda documentada sin deducir un comportamiento que la
  interfaz no expone.
- **Las letras d), e) y h) del art. 8.Diez no tienen entrada.** La baja definitiva del vehículo, la
  transferencia bancaria y la documentación a disposición de la Administración son requisitos de
  acreditación que el *scope* no recibe; no se prueba su cumplimiento.
- **El art. 8.Ocho.2.c) excluye las donaciones de dinero posteriores a la constitución**, salvo pago
  aplazado o financiación ajena de los cuarenta y dos meses anteriores. La spec congelada lo deja en
  el booleano `business_constituted_or_acquired_within_six_months`; §1 prueba el fallo del plazo, que
  es lo que la interfaz entrega.
- **Este ticket no tiene escala de impuesto**, así que no hay columna «cuota íntegra» del cuadro del
  BOE que cerrar contra los tramos (ADR 003 §1.2); la escala gallega es de `W5-ISD-GA-05` y `-06`.
- **No hay listas ni divisores en la interfaz**: ni `[]`, ni un elemento suelto, ni un denominador que
  blindar. Las clases de entrada declaradas por el ticket son `negative_money` y `boundary_dates`, y
  las dos tienen su evidencia en §9, §11 y §17.

## 1. Art. 8.Ocho: los requisitos de la letra 2 que anulan la reducción

El art. 8.Ocho.2 empieza diciendo «Para la aplicación de la reducción han de cumplirse los siguientes
requisitos». Ninguno de ellos modula el importe: se cumplen y la reducción se aplica con su tope, o
no se cumplen y no hay reducción. Cada escenario de esta sección deja una sola condición en `false`
sobre la situación base de §0.3 y espera `new_business_reduction_applies = false` con
`new_business_reduction = $0.00`.

Sin escritura pública con la voluntad del destino (`acceptance_formalized_in_public_deed_with_purpose`
a `false`): la letra b) dice que la aceptación «ha de formalizarse en escritura pública, en la que se
exprese la voluntad de que, si es dinero, se destine a la constitución o adquisición de una empresa o
negocio profesional», y cierra la puerta a subsanarla fuera del periodo voluntario: «No podrá
aplicarse la reducción si esta declaración no consta en el documento público».

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Deed_False:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Deed_False:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals false
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```

Constitución fuera del plazo de seis meses
(`business_constituted_or_acquired_within_six_months` a `false`): la letra c) exige que «La
constitución o adquisición de la empresa o del negocio profesional debe producirse en el plazo de seis
meses, a contar desde la fecha de formalización de la donación».

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Six_Months_False:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Six_Months_False:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals false
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```

Centro de gestión fuera de Galicia (`management_centre_or_tax_domicile_in_galicia` a `false`): la
letra d) exige que «El centro principal de gestión de la empresa o del negocio profesional, o el
domicilio fiscal de la entidad, debe encontrarse ubicado en Galicia».

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Galicia_Centre_False:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Galicia_Centre_False:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals false
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```

Centro no mantenido los cuatro años (`management_centre_kept_four_years` a `false`): la letra d) dice
que el centro «debe encontrarse ubicado en Galicia y mantenerse durante los cuatro años siguientes a
la fecha del devengo del impuesto».

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Centre_Kept_False:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Centre_Kept_False:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals false
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```

Contrato laboral no mantenido (`employment_contract_maintained_four_years` a `false`): la letra e)
exige, «En este periodo de cuatro años … un contrato laboral y a jornada completa, con una duración
mínima de un año y con alta en el régimen general de la Seguridad Social, con personas con residencia
habitual en Galicia distintas del/la contribuyente … y de los socios y socias o partícipes».

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Employment_Contract_False:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Employment_Contract_False:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals false
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```

Actividad y nivel de inversión no mantenidos (`activity_and_investment_level_maintained` a `false`):
la letra f) cierra la lista con «Durante el mismo plazo deberán mantenerse la actividad económica y el
nivel de inversión que se tome como base de la reducción».

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Activity_Level_False:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Activity_Level_False:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals false
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```

## 2. Art. 8.Ocho: la situación base y el control del porcentaje

Donación de 10.000,00 euros con todos los requisitos cumplidos y sin donaciones previas: 95 % de
10.000,00 = 9.500,00, que está por debajo de los 118.750,00 del límite, de modo que la reducción es
`$9,500.00`. La base del IRPF del donatario (art. 8.Ocho.2.a) y su patrimonio neto están a `$0.00`,
holgadamente dentro de sus umbrales.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Base:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Base:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $9,500.00
```

Una donación de veinte céntimos sirve de control del porcentaje: 95 % de $0.20 = $0.19 exacto al
céntimo, sin arrastrar redondeo.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Small_Donation_20_Cents:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Small_Donation_20_Cents:
  definition result.donation_amount equals $0.20
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $0.19
```


## 3. Fronteras de la base del IRPF del donatario — umbral $30,000.00

Art. 8.Ocho.2.a): «La suma de la base imponible total menos el mínimo personal y familiar a efectos del
impuesto sobre la renta de las personas físicas de la persona que recibe la donación … **no podrá ser
superior a 30.000 euros**». «No podrá ser superior a» es `<=` (ADR 003 §1.1), así que 30.000,00
exactos siguen cumpliendo y solo el céntimo superior incumple.

| `donee_income_tax_base_minus_allowance` | `applies` | `new_business_reduction` |
| ---: | :--- | ---: |
| $29,999.99 | `true` | $9,500.00 |
| $30,000.00 | `true` | $9,500.00 |
| $30,000.01 | `false` | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Income_Base_29_999_99:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Income_Base_29_999_99:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $29,999.99
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Income_Base_30_000_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Income_Base_30_000_00:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $30,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Income_Base_30_000_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Income_Base_30_000_01:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $30,000.01
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```
## 4. Fronteras del patrimonio neto del donatario — umbral $250,000.00

El segundo inciso del art. 8.Ocho.2.a) añade: «En la misma fecha, y conforme a las reglas de
valoración establecidas en el impuesto sobre el patrimonio, el patrimonio neto de este no podrá
superar el importe de 250.000 euros, excluida su vivienda habitual». «No podrá superar» es `<=`.

| `donee_net_wealth_excluding_habitual_home` | `applies` | `new_business_reduction` |
| ---: | :--- | ---: |
| $249,999.99 | `true` | $9,500.00 |
| $250,000.00 | `true` | $9,500.00 |
| $250,000.01 | `false` | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Net_Wealth_249_999_99:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Net_Wealth_249_999_99:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $249,999.99
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Net_Wealth_250_000_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Net_Wealth_250_000_00:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $250,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Net_Wealth_250_000_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Net_Wealth_250_000_01:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $250,000.01
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```
## 5. Frontera del límite de $118,750.00 (art. 8.Ocho.1)

El límite es de la reducción: 118.750,00 euros es lo máximo que se resta, y la base que lo agota es
118.750,00 ÷ 0,95 = 125.000,00 euros. Los tres escenarios atacan esa frontera con la base exacta y su
céntimo anterior y posterior.

| `donation_amount` | 95 % de la base | `new_business_reduction` |
| ---: | ---: | ---: |
| $124,999.99 | $118,749.9905 → $118,749.99 | $118,749.99 |
| $125,000.00 | $118,750.00 exacto | $118,750.00 |
| $125,000.01 | $118,750.0095 → $118,750.01 antes del tope | $118,750.00 |

En el primer caso el cuarto decimal es un cero y el valor es el mismo se redondee o se trunque. En el
tercero el tope muerde: el 95 % de 125.000,01 es 118.750,0095, que redondeado a céntimos es
118.750,01 y truncado es 118.750,00; en las dos lecturas el mínimo con el límite es `$118,750.00`, que
es lo que se comprueba. La reducción se aplica en los tres: el tope recorta el importe, no la
aplicación.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_118_749_99:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_118_749_99:
  definition result.donation_amount equals $124,999.99
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,749.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_118_750_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_118_750_00:
  definition result.donation_amount equals $125,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,750.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_118_750_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_118_750_01:
  definition result.donation_amount equals $125,000.01
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,750.00
```
## 6. Frontera del límite de $237,500.00 con discapacidad de al menos el 33 %

«En caso de que la persona que recibe la donación acredite un grado de discapacidad igual o superior
al 33 %, el límite será de 237.500 euros»: el tope se sustituye, no se suma. La base que agota el
nuevo límite es 237.500,00 ÷ 0,95 = 250.000,00 euros.

| `donee_disability_degree_at_least_33` | `donation_amount` | `new_business_reduction` |
| :--- | ---: | ---: |
| `true` | $249,999.99 | $237,499.99 |
| `true` | $250,000.00 | $237,500.00 |
| `true` | $250,000.01 | $237,500.00 |
| `false` | $250,000.00 | $118,750.00 |

La última fila es el control de que el 33 % sustituye el límite y no lo duplica: con el grado sin
acreditar, la misma donación de 250.000,00 se queda en el tope de 118.750,00. El producto es exacto en
las dos primeras: 95 % de 249.999,99 es 237.499,9905, cuyo cuarto decimal es cero, y el de 250.000,00
es 237.500,00. En la tercera, 95 % de 250.000,01 es 237.500,0095, que redondeado es $237,500.01 y el
tope rebaja a $237,500.00.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Disability_Cap_237_499_99:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Disability_Cap_237_499_99:
  definition result.donation_amount equals $249,999.99
  definition result.donee_disability_degree_at_least_33 equals true
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $237,499.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Disability_Cap_237_500_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Disability_Cap_237_500_00:
  definition result.donation_amount equals $250,000.00
  definition result.donee_disability_degree_at_least_33 equals true
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $237,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Disability_Cap_237_500_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Disability_Cap_237_500_01:
  definition result.donation_amount equals $250,000.01
  definition result.donee_disability_degree_at_least_33 equals true
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $237,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_No_Disability_Same_Donation:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_No_Disability_Same_Donation:
  definition result.donation_amount equals $250,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,750.00
```


## 7. El límite único de las donaciones sucesivas (art. 8.Ocho.1, párrafo segundo)

«Este límite es único y se aplica tanto en el caso de una sola donación como en el caso de donaciones
sucesivas, siempre que se otorguen a favor de la misma persona, provengan de uno o de distintos
ascendientes». El límite acota la reducción **acumulada**, así que la donación actual solo puede
consumir lo que quede: 118.750,00 − 95 % de las donaciones previas.

Donaciones previas de 200.000,00 euros: la reducción ya aplicada sería 95 % de 200.000,00 = 190.000,00,
que excede por sí sola los 118.750,00, de modo que el límite está agotado y la donación nueva de
10.000,00 no genera reducción: `$0.00` y `applies` a `false`. La misma conclusión se alcanza leyendo el
límite como un tope de las donaciones previas (200.000,00 > 118.750,00), así que el escenario no
depende de esa elección de lectura.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Previous_Exhausts_Cap:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Previous_Exhausts_Cap:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $200,000.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```
Donaciones previas de 125.000,00 euros: 95 % de 125.000,00 = 118.750,00, exactamente el límite, de modo
que no queda margen y la donación nueva de 10.000,00 no reduce nada: `$0.00` y `applies` a `false`. Es
la frontera exacta del consumo del límite único.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Previous_Exactly_Consumes_Cap:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Previous_Exactly_Consumes_Cap:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $125,000.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```
Donaciones previas de 100.000,00 euros con una donación nueva de 25.000,00: la reducción ya aplicada es
95 % de 100.000,00 = 95.000,00, el margen que queda es 118.750,00 − 95.000,00 = 23.750,00 y el 95 % de
la donación nueva es también 23.750,00. El mínimo es el margen, que coincide con el producto, así que la
reducción es `$23,750.00` y la reducción acumulada queda justo en el límite. Si el módulo restara del
límite el importe donado en vez de la reducción ya aplicada (118.750,00 − 100.000,00 = 18.750,00) daría
`$18,750.00`: ese es el error que este escenario discrimina, y el párrafo segundo del art. 8.Ocho.1 lo
descarta porque el límite lo es de la reducción, no de la base.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Previous_Partial_Remaining:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Previous_Partial_Remaining:
  definition result.donation_amount equals $25,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $100,000.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $23,750.00
```
## 8. Suelo $0 en el art. 8.Ocho: donación nula

Una donación de `$0.00` no tiene base que reducir y el 95 % es `$0.00`; no incumple ninguno de los
requisitos de la letra 2 y el límite único está intacto, así que la reducción se aplica con importe
cero. Una donación de `$0.01` da un 95 % de 0,0095 euros, que el redondeo único al céntimo más próximo
lleva a `$0.01` (ADR 003 §3.d); esa frontera se prueba en §20 y no se mezcla aquí con el suelo del cero.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Donation_Zero:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Donation_Zero:
  definition result.donation_amount equals $0.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $0.00
```
## 9. Clase `negative_money`: importes negativos en la interfaz del art. 8.Ocho

Un importe negativo es un dato fuera de dominio del llamador (ADR 003 §4.4): el texto no lo regula y el
*scope* no lo corrige ni inventa un resultado. Lo que sí está fijado es que la reducción no puede ser
negativa (ADR 003 §4.1; ADR 012 §11.3) y que un negativo en las donaciones previas no amplía el límite
más de la cuenta: con `-$500.00` el margen sería 118.750,00 + 475,00 = 119.225,00 en la lectura
aritmética, o 118.750,00 si el módulo acota el negativo en `$0`, y en las dos el 95 % de la donación
(9.500,00) cabe entero. La reducción esperada es `$9,500.00`.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Previous_Negative:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Previous_Negative:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals -$500.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $9,500.00
```
## 10. Art. 8.Diez: la situación base y los requisitos de forma y de plazo

Cada escenario de fallo deja una sola condición en `false` sobre la situación base del art. 8.Diez y
espera `wildfire_repair_reduction_applies = false` con `wildfire_repair_reduction = $0.00`. La base
declara una donación de 10.000,00 euros, que excede los 4.000,00 de la letra f), un daño de 50.000,00 y
ningún seguro, de modo que el tope activo sería el importe donado: 100 % de 10.000,00 = `$10,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_False:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_False:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals false
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = false
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Twelve_Months_False:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Twelve_Months_False:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals false
  assertion result.wildfire_repair_reduction_applies = false
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Base:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Base:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $10,000.00
```
## 11. Fronteras de la ventana de fechas — 2025-07-28 y 2026-06-30, ambos inclusive

El párrafo segundo del art. 8.Diez dice: «La reducción se aplicará a las donaciones o negocios jurídicos
a título gratuito inter vivos realizados **entre el 28 de julio de 2025 y el 30 de junio de 2026, ambos
inclusive**». El «ambos inclusive» cierra los dos extremos: el 28 de julio de 2025 y el 30 de junio de
2026 entran, el 27 de julio de 2025 y el 1 de julio de 2026 no.

| `donation_date` | `applies` | `wildfire_repair_reduction` |
| :--- | :--- | ---: |
| 2025-07-27 (día anterior al inicio) | `false` | $0.00 |
| 2025-07-28 (primer día incluido) | `true` | $10,000.00 |
| 2025-07-29 | `true` | $10,000.00 |
| 2026-02-28 (fin de mes dentro de la ventana) | `true` | $10,000.00 |
| 2026-06-30 (último día incluido, fin de mes) | `true` | $10,000.00 |
| 2026-07-01 (día siguiente al cierre) | `false` | $0.00 |
| 2024-02-29 (29 de febrero bisiesto, fuera de la ventana) | `false` | $0.00 |

Los dos escenarios de fecha fuera de ventana esperan además la reducción a `$0.00`: la ventana no
modula el importe, lo anula.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_Before_Window:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_Before_Window:
  definition result.donation_date equals |2025-07-27|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = false
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_First_Day_2025_07_28:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_First_Day_2025_07_28:
  definition result.donation_date equals |2025-07-28|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_Second_Day_2025_07_29:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_Second_Day_2025_07_29:
  definition result.donation_date equals |2025-07-29|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_End_Of_February_2026_02_28:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_End_Of_February_2026_02_28:
  definition result.donation_date equals |2026-02-28|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_Last_Day_2026_06_30:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_Last_Day_2026_06_30:
  definition result.donation_date equals |2026-06-30|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_After_Window:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_After_Window:
  definition result.donation_date equals |2026-07-01|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = false
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_Leap_Day_2024_02_29:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Date_Leap_Day_2024_02_29:
  definition result.donation_date equals |2024-02-29|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = false
  assertion result.wildfire_repair_reduction = $0.00
```

El 29 de febrero solo existe en año bisiesto: la fecha 2024-02-29 es anterior a la ventana y la
reducción no procede. Es la fecha de borde que rompe los cómputos cuando el módulo arrastra la fecha con
aritmética equivocada (ADR 003, divergencia D-2).




## 12. Fronteras del patrimonio previo — umbral $402,678.11

Art. 8.Diez.b): «El patrimonio previo del contribuyente **no podrá exceder** los 402.678,11 euros,
computado conforme a lo establecido en la Ley 19/1991». «No podrá exceder» es `<=`, y el umbral tiene
céntimos publicados: los tres puntos son 402.678,10, 402.678,11 y 402.678,12.

| `donee_previous_wealth` | `applies` | `wildfire_repair_reduction` |
| ---: | :--- | ---: |
| $402,678.10 | `true` | $10,000.00 |
| $402,678.11 | `true` | $10,000.00 |
| $402,678.12 | `false` | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Wealth_402_678_10:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Wealth_402_678_10:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $402,678.10
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Wealth_402_678_11:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Wealth_402_678_11:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $402,678.11
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Wealth_402_678_12:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Wealth_402_678_12:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $402,678.12
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = false
  assertion result.wildfire_repair_reduction = $0.00
```

## 13. Frontera de la base máxima de $250,000.00 (art. 8.Diez.a)

«La base máxima de la reducción para el contribuyente, haya habido una o varias donaciones, de uno o
varios donadores, no podrá exceder los 250.000 euros»: es un tope acumulado por contribuyente y la
reducción del 100 % no puede pasar de lo que quede, 250.000,00 menos las reducciones ya practicadas. Con
una donación de 10.000,00 euros basta con estar en la frontera del tope para ver el recorte.

| `previous_reductions_to_same_taxpayer_amount` | margen | `wildfire_repair_reduction` |
| ---: | ---: | ---: |
| $249,999.99 | $0.01 | $0.01 |
| $250,000.00 | $0.00 | $0.00 |
| $250,000.01 | −$0.01, acotado en $0.00 | $0.00 |

El tercer caso es el suelo de la resta: sin acotar en `$0` el margen, la reducción saldría negativa, que
es lo que el ADR 003 §4.1 prohíbe.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Cap_Remaining_0_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Cap_Remaining_0_01:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $249,999.99
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Cap_Remaining_0_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Cap_Remaining_0_00:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $250,000.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Cap_Remaining_Floored:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Cap_Remaining_Floored:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $250,000.01
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction = $0.00
```
## 14. El tope por bien del art. 8.Diez.c): daño sufrido menos ayudas y seguros

«En ningún caso la cantidad objeto de reducción para cada bien podrá ser superior a la diferencia entre
el daño sufrido y las cantidades recibidas por ayudas o coberturas de seguro». Con daño de 10.000,00 y
ayudas de 4.000,00, lo no cubierto es 6.000,00 y la donación de 8.000,00 se rebaja a `$6,000.00`. Si las
ayudas igualan el daño la diferencia es cero y la reducción es `$0.00`; si lo superan, la diferencia es
negativa y el suelo del ADR 003 §4.1 la deja en `$0.00`, no en un importe a devolver.

| `suffered_damage_amount` | `public_aid_and_insurance_received` | `donated_amount` | `wildfire_repair_reduction` |
| ---: | ---: | ---: | ---: |
| $10,000.00 | $4,000.00 | $8,000.00 | $6,000.00 |
| $10,000.00 | $9,999.99 | $8,000.00 | $0.01 |
| $10,000.00 | $10,000.00 | $8,000.00 | $0.00 |
| $10,000.00 | $10,000.01 | $8,000.00 | $0.00 |
| $10,000.00 | $0.00 | $1,000.00 | $1,000.00 |
| $0.00 | $0.00 | $10,000.00 | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Damage_Not_Covered_Partial:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Damage_Not_Covered_Partial:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $8,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $10,000.00
  definition result.public_aid_and_insurance_received equals $4,000.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Damage_Not_Covered_0_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Damage_Not_Covered_0_01:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $8,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $10,000.00
  definition result.public_aid_and_insurance_received equals $9,999.99
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Damage_Fully_Covered:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Damage_Fully_Covered:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $8,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $10,000.00
  definition result.public_aid_and_insurance_received equals $10,000.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Aid_Exceeds_Damage_Floored:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Aid_Exceeds_Damage_Floored:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $8,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $10,000.00
  definition result.public_aid_and_insurance_received equals $10,000.01
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Donated_Below_Damage:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Donated_Below_Damage:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $1,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $10,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_No_Damage:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_No_Damage:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $0.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction = $0.00
```
## 15. Frontera de los $4,000.00 de la letra f) (escritura pública)

Art. 8.Diez.f): «La adquisición deberá efectuarse en documento público o formalizarse de este modo dentro
del plazo de presentación de la autoliquidación del impuesto, en aquellos supuestos en los que el valor de
lo donado … exceda los 4.000 euros». El «exceda» es `>` (ADR 003 §1.1): con 4.000,00 exactos la
escritura todavía no se exige y con 4.000,01 sí.

La `catala-metadata` congelada reduce la letra a un booleano del llamador, así que la frontera no
discrimina la salida: en los tres escenarios la escritura está formalizada y el único tope activo es el
importe donado, porque el daño (50.000,00) lo supera. Lo que se comprueba es que el 100 % del art. 8.Diez
no introduce ningún redondeo en los tres literales.

| `donated_amount` | `wildfire_repair_reduction` |
| ---: | ---: |
| $3,999.99 | $3,999.99 |
| $4,000.00 | $4,000.00 |
| $4,000.01 | $4,000.01 |

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Threshold_3_999_99:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Threshold_3_999_99:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $3,999.99
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $3,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Threshold_4_000_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Threshold_4_000_00:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $4,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Threshold_4_000_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Threshold_4_000_01:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $4,000.01
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $4,000.01
```
## 16. Los tres topes del art. 8.Diez actuando juntos

El texto no autoriza prorrateo: la reducción es el menor de los tres importes legales, cada uno con su
propio límite. Tres escenarios donde muerde un tope distinto y uno donde muerden los tres.

| `previous_reductions…` | `donated_amount` | `suffered_damage` | `wildfire_repair_reduction` |
| ---: | ---: | ---: | ---: |
| $0.00 | $20,000.00 | $15,000.00 | $15,000.00 (muerde el daño) |
| $240,000.00 | $20,000.00 | $15,000.00 | $10,000.00 (muerde la base máxima) |
| $245,000.00 | $20,000.00 | $3,000.00 | $3,000.00 (muerde el daño, no la base) |
| $249,999.99 | $1,000.00 | $500.00 | $0.01 (muerden los tres) |

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Damage_Binds:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Damage_Binds:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $20,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $15,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $15,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Cap_250_000_Binds:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Cap_250_000_Binds:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $20,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $240,000.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $15,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Damage_Binds_Not_Cap:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Damage_Binds_Not_Cap:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $20,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $245,000.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $3,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Three_Caps_Meet:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Three_Caps_Meet:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $1,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $249,999.99
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $500.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction = $0.01
```
## 17. Suelo $0 y clase `negative_money` en el art. 8.Diez

Donación de `$0.00`: el 100 % de cero es `$0.00`. Donación de `$0.01`: el 100 % es `$0.01` exacto, que es
el punto inferior del suelo. Con un patrimonio previo negativo (`-$1,000.00`) el requisito de la letra b)
se cumple —un importe negativo no «excede» 402.678,11 euros— y la reducción es la del importe donado; el
negativo es un dato fuera de dominio del llamador y el *scope* no lo corrige (ADR 003 §4.4). Una donación
negativa de `-$1,000.00`, en fin, no genera una reducción negativa: el suelo del ADR 003 §4.1 la deja en
`$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Donation_Zero:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Donation_Zero:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $0.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Donation_One_Cent:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Donation_One_Cent:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $0.01
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Negative_Wealth:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Negative_Wealth:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $10,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals -$1,000.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Negative_Donation:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Negative_Donation:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals -$1,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction = $0.00
```
## 18. Pares del art. 8.Ocho.1: el grado de discapacidad es lo único que cambia y el tope cambia de límite

Los literales de §5 y §6 prueban cada tope con un valor del grado fijo, y por eso un módulo que aplicara
siempre 118.750,00 —o siempre 237.500,00— pasaría la batería entera sin que nada lo delatara (es lo que
anota el hallazgo H-4 de `docs/AUDIT_W5_ISD_2026-12-15.md` §6). La única forma de discriminar la elección
del tope con la `catala-metadata` congelada es el **par**: mismo `donation_amount` y mismo resto de
entradas, `donee_disability_degree_at_least_33` como única variable, y dos importes esperados distintos.

El tope del art. 8.Ocho.1 lo es de la **reducción**, así que los tres literales de cada tope se escriben
con la donación que lo agota: 118.750,00 ÷ 0,95 = 125.000,00 y 237.500,00 ÷ 0,95 = 250.000,00. El 95 % de
esos importes es exacto al céntimo, de modo que el valor del tope se prueba sin arrastrar redondeo.

| `donation_amount` | 95 % antes del tope | grado `false` | grado `true` | ¿discrimina el grado? |
| ---: | ---: | ---: | ---: | :--- |
| $124,999.99 | $118,749.99 | $118,749.99 (§5) | $118,749.99 (§18.1) | no: las dos quedan bajo el tope menor |
| $125,000.00 | $118,750.00 | $118,750.00 (§5) | $118,750.00 (§18.2) | no: es el valor exacto del tope menor |
| $125,000.01 | $118,750.01 | $118,750.00 (§5, muerde el tope) | $118,750.01 (§18.3) | **sí: un céntimo** |
| $150,000.00 | $142,500.00 | $118,750.00 (§18.4) | $142,500.00 (§18.5) | **sí: 23.750,00** |
| $249,999.99 | $237,499.99 | $118,750.00 (§18.6) | $237,499.99 (§6) | **sí: 118.749,99** |
| $250,000.00 | $237,500.00 | $118,750.00 (§6) | $237,500.00 (§6) | **sí: 118.750,00** |
| $250,000.01 | $237,500.01 | $118,750.00 (§18.7) | $237,500.00 (§6, muerde el tope) | **sí: 118.750,00** |

Dos consecuencias del cuadro:

1. **Por debajo de 125.000,00 la elección del tope no tiene consecuencia observable**, porque el 95 % no
   llega al tope menor. Los dos primeros literales se añaden como testigos de invariancia: si el módulo
   devolviera ahí una reducción de 237.500,00 estaría inventando base, y no solo eligiendo mal el tope.
2. **La separación entre los dos topes se ve en los cinco pares restantes**, y el más fino (§18.3) la fija
   en un céntimo: el 95 % de 125.000,01 es 118.750,0095, que redondeado al céntimo más próximo
   (ADR 003 §3.d) es 118.750,01 antes del tope; con el grado sin acreditar el tope lo rebaja a 118.750,00
   y con el grado acreditado se queda entero.

### 18.1. Un céntimo por debajo del tope menor, con el grado acreditado

124.999,99 × 0,95 = 118.749,9905 euros, es decir 11.874.999,05 céntimos, que se redondean a 11.874.999
céntimos: la reducción es `$118,749.99`. Con el grado acreditado el tope aplicable es 237.500,00 y no
llega a morder, así que el importe es el mismo que el del testigo sin grado de §5: es el control de que
el grado no multiplica el límite por sí solo.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_118_749_99_With_Disability:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_118_749_99_With_Disability:
  definition result.donation_amount equals $124,999.99
  definition result.donee_disability_degree_at_least_33 equals true
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,749.99
```

### 18.2. El valor exacto del tope menor, con el grado acreditado

125.000,00 × 0,95 = 118.750,00 exactos: la base agota el tope y la reducción es `$118,750.00`, no un
céntimo más. Es el mismo importe que el del testigo sin grado de §5, y por eso el par documenta que la
aritmética del 95 % es la misma con independencia del tope elegido.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_118_750_00_With_Disability:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_118_750_00_With_Disability:
  definition result.donation_amount equals $125,000.00
  definition result.donee_disability_degree_at_least_33 equals true
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,750.00
```

### 18.3. Un céntimo por encima del tope menor: el par que discrimina de verdad

125.000,01 × 0,95 = 118.750,0095 euros, o sea 11.875.000,95 céntimos, que se redondean a 11.875.001
céntimos: 118.750,01 antes del tope. Con el grado acreditado el tope es 237.500,00 y no muerde, de modo
que la reducción es `$118,750.01`; con el grado sin acreditar (§5) el tope de 118.750,00 la rebaja a
`$118,750.00`. **Misma entrada salvo el booleano, un céntimo de diferencia**: un módulo que aplique
siempre el mismo tope falla en una de las dos ramas.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_118_750_01_With_Disability:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_118_750_01_With_Disability:
  definition result.donation_amount equals $125,000.01
  definition result.donee_disability_degree_at_least_33 equals true
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,750.01
```

### 18.4 y 18.5. Un punto interior del intervalo en el que los dos topes difieren

150.000,00 × 0,95 = 142.500,00 exactos, holgadamente por encima de 118.750,00 y por debajo de 237.500,00.
Con el grado sin acreditar la reducción es `$118,750.00` (muerde el tope) y con el grado acreditado es
`$142,500.00` (no muerde): el par separa los dos topes en 23.750,00 euros sin ningún céntimo de por medio,
así que la diferencia no puede atribuirse al redondeo del producto.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_150_000_00_No_Disability:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_150_000_00_No_Disability:
  definition result.donation_amount equals $150,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,750.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_150_000_00_With_Disability:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_150_000_00_With_Disability:
  definition result.donation_amount equals $150,000.00
  definition result.donee_disability_degree_at_least_33 equals true
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $142,500.00
```

### 18.6. Un céntimo por debajo del tope mayor, sin el grado

249.999,99 × 0,95 = 237.499,9905 euros, es decir 23.749.999,05 céntimos, que se redondean a 23.749.999
céntimos: `$237,499.99` antes del tope. Sin el grado acreditado el tope es 118.750,00 y la reducción es
`$118,750.00`; el testigo con el grado acreditado es el `..._Disability_Cap_237_499_99` de §6, que da
`$237,499.99`. El par completa el literal por debajo del tope mayor con la única variable que lo elige.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_237_499_99_No_Disability:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_237_499_99_No_Disability:
  definition result.donation_amount equals $249,999.99
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,750.00
```

### 18.7. Un céntimo por encima del tope mayor, sin el grado

250.000,01 × 0,95 = 237.500,0095 euros, o sea 23.750.000,95 céntimos, que se redondean a 23.750.001
céntimos: 237.500,01 antes del tope. Sin el grado la reducción es `$118,750.00`; el testigo con el grado
acreditado es el `..._Disability_Cap_237_500_01` de §6, que da `$237,500.00` porque ahí muerde el tope
mayor. Los dos casos juntos fijan los dos extremos del literal superior con el grado como única variable.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_237_500_01_No_Disability:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Cap_237_500_01_No_Disability:
  definition result.donation_amount equals $250,000.01
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,750.00
```

### 18.8. El límite único con el tope mayor: el par que cambia `applies`

«Este límite es único y se aplica tanto en el caso de una sola donación como en el caso de donaciones
sucesivas»: el tope acota la reducción **acumulada**, así que la donación nueva solo consume el margen.
Con donaciones previas de 125.000,00, la reducción ya aplicada es 95 % de 125.000,00 = 118.750,00. Sin el
grado acreditado el margen es 118.750,00 − 118.750,00 = 0,00 y la donación nueva de 10.000,00 no reduce
nada (§7). Con el grado acreditado el tope es 237.500,00 y el margen es 237.500,00 − 118.750,00 =
118.750,00, de modo que el 95 % de la donación nueva (9.500,00) cabe entero: `$9,500.00`. El par no cambia
un céntimo del tope, cambia la **aplicación** —de `false` a `true`—, y es el escenario que más castiga un
módulo que ignore el grado o que confunda el tope con un importe de base.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Previous_125_000_00_With_Disability:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Previous_125_000_00_With_Disability:
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals true
  definition result.previous_donations_to_same_donee_amount equals $125,000.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $9,500.00
```

## 19. La letra f) del art. 8.Diez con base residual: los tres literales de $4.000,00 y la base agotada

El §15 probó los tres literales con el daño (50.000,00) y la base máxima del art. 8.Diez.a) intactos, y
ahí la reducción **es** el importe donado: los tres casos devuelven su propia entrada y ninguno distingue
nada, que es exactamente lo que anota H-4. La frontera solo discrimina si otro tope muerde de forma
distinta a un lado y a otro de 4.000,00, y eso se consigue con la base residual del art. 8.Diez.c): «En
ningún caso la cantidad objeto de reducción para cada bien podrá ser superior a la diferencia entre el
daño sufrido y las cantidades recibidas por ayudas o coberturas de seguro». Con daño de 6.000,00 y ayudas
de 2.000,00 la diferencia es 4.000,00 exactos, de modo que el céntimo de más deja de reducirse.

| `donated_amount` | daño − ayudas | base máxima libre | `wildfire_repair_reduction` | qué muerde |
| ---: | ---: | ---: | ---: | :--- |
| $3,999.99 | $4,000.00 | $250,000.00 | $3,999.99 | el importe donado |
| $4,000.00 | $4,000.00 | $250,000.00 | $4,000.00 | los dos a la vez |
| $4,000.01 | $4,000.00 | $250,000.00 | $4,000.00 | la base residual |
| $4,000.01 | $50,000.00 | $0.01 | $0.01 | la base máxima |
| $4,000.00 | $50,000.00 | $0.00 | $0.00 | la base máxima, agotada |
| $4,000.01 | $50,000.00 | $0.00 | $0.00 | la base máxima, agotada |

El umbral de 4.000,00 **no es un cálculo del *scope***: la `catala-metadata` congelada lo deja en el
booleano `acquisition_formalized_in_public_deed` («la forma del documento no es un cálculo», nota del
Planner en el fragmento). Por eso los seis escenarios se declaran con la escritura formalizada —las dos
lecturas de la letra f) dan entonces el mismo resultado— y lo que se comprueba es que la base residual del
art. 8.Diez.c) y la base máxima del art. 8.Diez.a) se comportan igual a los dos lados de 4.000,00. La
lectura «con 3.999,99 la escritura no se exige, luego el booleano puede llegar en `false` y la reducción
se aplica igual» **no se asevera aquí**: el contrato no dice si el *scope* trata ese booleano como
requisito cumplido o como hecho acreditado, y las dos lecturas darían salidas distintas con la misma
entrada. Se escala como duda con el cierre del ticket en lugar de inventar el esperado (misma regla que
§0.4).

### 19.1 a 19.3. La base residual muerde justo en 4.000,00

Con daño de 6.000,00 y ayudas de 2.000,00 la diferencia no cubierta es 4.000,00: con 3.999,99 donados la
reducción es `$3,999.99` (muerde el importe donado), con 4.000,00 es `$4,000.00` (los dos topes coinciden)
y con 4.000,01 es `$4,000.00` porque el céntimo que excede la diferencia no se reduce. Los tres literales
dan dos valores distintos —antes daban tres valores iguales a su propia entrada— y el par 4.000,00 /
4.000,01 es el que fija la frontera.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Frontier_Residual_3_999_99:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Frontier_Residual_3_999_99:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $3,999.99
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $6,000.00
  definition result.public_aid_and_insurance_received equals $2,000.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $3,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Frontier_Residual_4_000_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Frontier_Residual_4_000_00:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $4,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $6,000.00
  definition result.public_aid_and_insurance_received equals $2,000.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Frontier_Residual_4_000_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Frontier_Residual_4_000_01:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $4,000.01
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $6,000.00
  definition result.public_aid_and_insurance_received equals $2,000.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $4,000.00
```

### 19.4. La base máxima del art. 8.Diez.a) reducida a un céntimo

«La base máxima de la reducción para el contribuyente, haya habido una o varias donaciones, de uno o
varios donadores, no podrá exceder los 250.000 euros»: con reducciones previas de 249.999,99 queda un
céntimo. Donar 4.000,01 —el literal que ya exige documento público— no amplía la base: la reducción es
`$0.01`. Sin el tope del art. 8.Diez.a) el esperado sería 4.000,01, y por eso el caso discrimina que la
base máxima se compara con el importe donado y no se recalcula a partir de él.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Frontier_Cap_One_Cent_Remaining:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Frontier_Cap_One_Cent_Remaining:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $4,000.01
  definition result.previous_reductions_to_same_taxpayer_amount equals $249,999.99
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction = $0.01
```

### 19.5 y 19.6. La base residual agotada: los dos lados de la frontera dan cero

Si las reducciones ya aplicadas agotan los 250.000,00, el margen es cero y la reducción también, tanto en
el literal 4.000,00 (donde la letra f) no exige escritura) como en el 4.000,01 (donde sí la exige): el
umbral de la letra f) no tiene ninguna base sobre la que operar. Es el caso que separa «el requisito de
forma no se cumple» de «no queda base que reducir», y el que impide que un módulo derive la reducción del
importe donado cuando el tope acumulado ya está consumido. El margen negativo se acota en `$0` (ADR 003
§4.1; ADR 031 §1) y por eso el 4.000,01 de un escenario con 250.000,01 de reducciones previas daría
también `$0.00`; el suelo del tope ya está probado en §13 y aquí se fija el del umbral.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Frontier_Cap_Exhausted_4_000_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Frontier_Cap_Exhausted_4_000_00:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $4,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $250,000.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Frontier_Cap_Exhausted_4_000_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction

scope Test_Oracle_Galicia_Isd_GA04_Wildfire_Deed_Frontier_Cap_Exhausted_4_000_01:
  definition result.donation_date equals |2025-09-15|
  definition result.donated_amount equals $4,000.01
  definition result.previous_reductions_to_same_taxpayer_amount equals $250,000.00
  definition result.donee_previous_wealth equals $0.00
  definition result.suffered_damage_amount equals $50,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction = $0.00
```

## 20. Suelo del art. 8.Ocho: la donación de un céntimo

El §8 cerró el suelo con la donación nula; faltaba el otro extremo, `$0.01`, que H-4 anota como no probado
en este *scope*. El 95 % de 0,01 euros es 0,0095, que no es un céntimo exacto pero sí se resuelve con la
regla vigente: la cadena se arrastra exacta y se redondea una sola vez al céntimo más próximo con la mitad
al alza (ADR 003 §3.d), de modo que 0,0095 euros son 0,95 céntimos y la reducción es `$0.01`. Truncar
daría `$0.00` y ese es el defecto que el caso discrimina.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_GA04_New_Business_Donation_One_Cent:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction

scope Test_Oracle_Galicia_Isd_GA04_New_Business_Donation_One_Cent:
  definition result.donation_amount equals $0.01
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $0.00
  definition result.donee_net_wealth_excluding_habitual_home equals $0.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $0.01
```

## 21. Resumen de la cobertura

- **Art. 8.Ocho.1, límite de 118.750,00**: 124.999,99 / 125.000,00 / 125.000,01 (§5); límite único con
  donaciones previas de 100.000,00, 125.000,00 y 200.000,00 (§7).
- **Art. 8.Ocho.1, límite de 237.500,00 con el 33 %**: 249.999,99 / 250.000,00 / 250.000,01 y el control
  con el grado sin acreditar (§6).
- **Art. 8.Ocho.2.a), 30.000,00 de base del IRPF**: 29.999,99 / 30.000,00 / 30.000,01 (§3).
- **Art. 8.Ocho.2.a), 250.000,00 de patrimonio neto**: 249.999,99 / 250.000,00 / 250.000,01 (§4).
- **Art. 8.Ocho.2.b) a f)**: los seis requisitos, uno por escenario (§1).
- **Art. 8.Diez, ventana de fechas**: 2025-07-27 / 2025-07-28 / 2025-07-29 / 2026-02-28 / 2026-06-30 /
  2026-07-01 / 2024-02-29 (§11).
- **Art. 8.Diez.a), 250.000,00 acumulados**: 249.999,99 / 250.000,00 / 250.000,01 de reducciones previas
  (§13) y los cuatro mínimos de §16.
- **Art. 8.Diez.b), 402.678,11**: 402.678,10 / 402.678,11 / 402.678,12 (§12).
- **Art. 8.Diez.c)**: daño no cubierto de 6.000,00, 0,01, 0,00, negativo acotado y donación menor que el
  daño (§14).
- **Art. 8.Diez.f), 4.000,00**: 3.999,99 / 4.000,00 / 4.000,01 (§15).
- **Suelo $0**: 0,00 y 0,01 en los dos *scopes* (§8 y §17).
- **`negative_money`**: `-$500.00` en las donaciones previas (§9), `-$1,000.00` en el patrimonio previo y
  en la donación (§17).
- **`boundary_dates`**: fin de mes (2026-06-30 y 2026-02-28) y 29 de febrero de 2024 (§11).
- **Fronteras que discriminan el tope del art. 8.Ocho.1 (H-4)**: ocho pares con el grado de discapacidad
  como única variable —124.999,99, 125.000,00 y 125.000,01 con el grado acreditado, 150.000,00 con y sin
  grado, 249.999,99 y 250.000,01 sin grado— y el par del límite único con donaciones previas de 125.000,00,
  que pasa de `applies = false` a `true` (§18).
- **Fronteras de la letra f) del art. 8.Diez que discriminan (H-4)**: los tres literales de 4.000,00 con la
  base residual del art. 8.Diez.c) en 4.000,00 exactos (3.999,99 / 4.000,00 / 4.000,01 → 3.999,99 / 4.000,00
  / 4.000,00), la base máxima reducida a 0,01 y la base máxima agotada a los dos lados del umbral (§19).
- **Suelo $0 del *scope* de empresa nueva**: 0,00 en §8 y 0,01 en §20 (95 % de 0,01 = 0,0095 → `$0.01`).

