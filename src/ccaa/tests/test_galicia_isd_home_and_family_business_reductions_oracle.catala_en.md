> Using Galicia_isd_home_and_family_business_reductions

# Tests (Oracle) — W5-ISD-GA-02 Reducciones gallegas del 95 % por dinero donado para la primera vivienda habitual y del 99 % por empresa familiar

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), artículo 8, apartados Tres (líneas 974-988) y Cuatro
(líneas 990-1014); `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
`ecc4d995586c21893790b4a1b83594d88cdb9b58`), arts. 9.1.b) (línea 198), 16 (líneas 284-286) y 17
(líneas 290-294). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave5_backlog/isd_donaciones.json`, en su versión recongelada por
`docs/ADR/038-recongelado-isd-02-ga-02-y-umbral-ga-03.md` §2: la entrada
`wealth_tax_business_exemption_fraction` es un `decimal` en `[0, 1]` —no un booleano— que transporta la
proporción del párrafo cuarto del art. 8.Cuatro. Huella de la spec vigente:
`baf304699258c1ea2eb3ccd6aa4bac5dac17ab76861a18036d98f2bc6761a56b`.

## 0. Texto de los artículos (cita literal)

### Art. 8.Tres — reducción del 95 % por dinero destinado a la primera vivienda habitual

```text
Tres. Reducción por la adquisición de dinero destinado a la adquisición de una vivienda habitual en Galicia.

En las donaciones a hijos y descendientes de dinero destinado a la adquisición de su vivienda habitual se aplicará una reducción del 95% de la base imponible del impuesto, siempre que se cumplan los siguientes requisitos:

a) La persona donataria deberá ser menor de 35 años o mujer víctima de violencia de género. En el primer caso debe tratarse de la adquisición de su primera vivienda habitual. En el segundo, no debe ser titular de otra vivienda.

b) El importe de la donación no podrá sobrepasar los 60.000 euros. Este límite es único y se aplica tanto en el caso de una sola donación como en el caso de donaciones sucesivas, siempre que se otorgasen a favor de la misma persona donataria, provengan de uno o de distintos ascendientes. En caso de que el importe de la donación o donaciones a que se refiere este artículo sobrepasase esta cantidad, no habrá derecho a reducción alguna.

c) La suma de la base imponible total menos el mínimo personal y familiar a efectos del IRPF del donatario, correspondiente al último periodo impositivo, cuyo plazo reglamentario de declaración estuviese concluido a la fecha del devengo de la primera donación, no podrá ser superior a 30.000 euros.

d) La donación ha de formalizarse en escritura pública en la que se exprese la voluntad de que el dinero donado se destine a la adquisición de la vivienda habitual de la persona donataria. En caso de los menores de 35 años habrá de constar también que se trata de su primera vivienda habitual. Esta declaración de voluntad habrá de ser simultánea a la donación.

e) La persona donataria deberá adquirir una vivienda ubicada en Galicia en los seis meses siguientes a la donación. En caso de haber varias donaciones, el plazo se computará desde la fecha de la primera donación. La reducción no se aplicará a donaciones de dinero posteriores a la compra de la vivienda, salvo en los supuestos de adquisición con precio aplazado o financiación ajena, siempre que se acreditase que el importe del dinero donado se destina al pago del precio pendiente o a la cancelación total o parcial del crédito, con el plazo, límites y requisitos establecidos en los apartados anteriores, salvo en la forma de computar el plazo de seis meses, que se hará para cada donación.

f) La acreditación de la situación de violencia de género se hará según lo dispuesto en la Ley 11/2007, de 27 de julio, gallega para la prevención y el tratamiento integral de la violencia de género.
```

### Art. 8.Cuatro — reducción del 99 % por empresa individual, negocio profesional o participaciones

```text
Cuatro. Reducción por la adquisición de bienes y derechos afectos a una actividad económica y de participaciones en entidades.

En los casos de transmisión de participaciones inter vivos de una empresa individual o de un negocio profesional o de participaciones en entidades, se aplicará una reducción en la base imponible, para determinar la base liquidable, del 99 % del valor de adquisición, siempre que concurran las siguientes condiciones:

a) Que la persona donante tenga 65 años o más o se encuentre en situación de incapacidad permanente en grado de absoluta o grande invalidez.
```

Las letras b) a g) del apartado Cuatro se citan en §1.2 con su texto exacto.

### Art. 9.1.b) — la base imponible de la donación

```text
b) En las donaciones y demás transmisiones lucrativas ''inter vivos'' equiparables, el valor neto de los bienes y derechos adquiridos, entendiéndose como tal el valor de los bienes y derechos minorado por las cargas y deudas que fueren deducibles.
```

## 1. Reglas de traducción aplicadas (ADR 003 y `AGENTS.md`)

| Fórmula del BOE | Operador / lectura | Fuente |
| :--- | :--- | :--- |
| «deberá ser menor de 35 años» (art. 8.Tres.a) | `donee_completed_age < 35` | ADR 003 §1.1, fila «inferior a / menor de U»: el valor exacto queda fuera |
| «tenga 65 años o más» (art. 8.Cuatro.a) | `donor_completed_age >= 65` | ADR 003 §1.1, fila «igual o superior a U»; ADR 002 y ADR 003 §1.3 |
| «no podrá sobrepasar los 60.000 euros» (art. 8.Tres.b) | `donation + previous <= $60,000.00` | ADR 003 §1.1, fila «no supere U»: el valor exacto queda dentro |
| «no podrá ser superior a 30.000 euros» (art. 8.Tres.c) | `<= $30,000.00` | ADR 003 §1.1, fila «no supere U» |
| «en los seis meses siguientes a la donación» (art. 8.Tres.e) | `first_donation_date < fecha <= Date.add_round_down of first_donation_date, 6 month` | ADR 003 §2.1, fila «dentro del año siguiente a F»: inicio excluido, final incluido; §2.2 para el fin de mes |
| «reducción del 95% de la base imponible» (art. 8.Tres) | `donation_amount × 95 / 100`, una sola conversión a `money` | ADR 003 §3.c y §3.d; `AGENTS.md` §5.4 |
| «del 99 % del valor de adquisición» (art. 8.Cuatro) | `donated_business_acquisition_value × 99 / 100`, una sola conversión | ADR 003 §3.c y §3.d |
| toda reducción | se acota en `$0` | ADR 003 §4.1 |

### 1.1 Cómo se compone la reducción del art. 8.Tres

El texto encadena seis requisitos que **condicionan el derecho** (apartados a a e; la letra f es
probatoria y no recibe campo). Incumplido uno, «no habrá derecho a reducción alguna» (art. 8.Tres.b,
último inciso), que es una regla de todo el precepto y no solo del límite de importe.

1. **Art. 8.Tres.a) — dos ramas alternativas de donatario.** «menor de 35 años **o** mujer víctima de
   violencia de género», con una exigencia propia de cada rama: en la primera, que sea «la adquisición
   de su primera vivienda habitual»; en la segunda, que «no debe ser titular de otra vivienda». Se
   modela como disyunción de las dos ramas completas:
   `(edad < 35 and primera_vivienda) or (víctima and not otra_vivienda)`. Un donatario de 40 años
   víctima de violencia de género no necesita que la vivienda sea la primera.
2. **Art. 8.Tres.b) — límite único y acumulado de 60.000 euros.** «Este límite es único y se aplica
   tanto en el caso de una sola donación como en el caso de donaciones sucesivas [...] provengan de uno
   o de distintos ascendientes». Lo que se compara con el umbral es la **suma** de la donación del
   devengo y las anteriores a la misma donataria, que es el dato que entrega
   `previous_donations_to_same_donee_amount`. Superado el límite, la reducción es **cero**, no la
   reducción de los primeros 60.000 euros.
3. **Art. 8.Tres.c) — límite de renta del donatario.** «La suma de la base imponible total menos el
   mínimo personal y familiar [...] no podrá ser superior a 30.000 euros». Entra ya calculado en
   `donee_income_tax_base_minus_allowance`; es una condición de derecho, no un prorrateo.
4. **Art. 8.Tres.d) — escritura pública y simultaneidad.** Los dos booleanos
   (`donation_formalized_in_public_deed`, `purpose_declaration_simultaneous_with_donation`) son
   requisitos acumulativos: «La donación ha de formalizarse en escritura pública [...] Esta declaración
   de voluntad habrá de ser simultánea a la donación».
5. **Art. 8.Tres.e) — plazo de seis meses y su excepción.** La donataria «deberá adquirir una vivienda
   ubicada en Galicia en los seis meses siguientes a la donación», contados «desde la fecha de la
   primera donación» cuando hay varias. La segunda frase del apartado prohíbe la reducción para
   «donaciones de dinero posteriores a la compra de la vivienda», salvo adquisición con precio
   aplazado o financiación ajena acreditada; y esa excepción **no suprime el plazo**: el propio inciso
   termina diciendo «con el plazo, límites y requisitos establecidos en los apartados anteriores, salvo
   en la forma de computar el plazo de seis meses, que se hará para cada donación».
6. **Art. 8.Tres, primer párrafo — base sobre la que se aplica el 95 %.** La reducción es del «95% de la
   base imponible del impuesto», y la base imponible de una donación es, por el art. 9.1.b), «el valor
   neto de los bienes y derechos adquiridos», es decir, el importe de **esta** donación
   (`donation_amount`). Las donaciones anteriores solo sirven para el límite del apartado b): ya
   tributaron en su devengo y su base no se reduce otra vez.

### 1.2 Cómo se compone la reducción del art. 8.Cuatro

Textos de las letras b) a g) que fijan cada condición:

b) Que, si la persona donante viene ejerciendo funciones de dirección, deje de ejercer y percibir
remuneraciones por el ejercicio de dichas funciones en el plazo de un año desde el momento de la
transmisión. A estos efectos, no se entenderá comprendida entre las funciones de dirección la mera
pertenencia al consejo de administración de la sociedad.

c) Que el centro principal de gestión de la empresa o del negocio profesional, o el domicilio fiscal de
la entidad, se encuentre situado en Galicia y que se mantenga durante los cinco años siguientes a la
fecha del devengo del impuesto.

d) Que, en la fecha del devengo del impuesto, a la empresa individual, al negocio profesional o a las
participaciones les sea aplicable la exención regulada en el número 8 del artículo 4 de la Ley 19/1991,
de 6 de junio, del impuesto sobre el patrimonio. [Y el párrafo siguiente: en caso de derecho parcial a la
exención, la reducción se aplica «en la misma proporción».]

e) Que la adquisición corresponda al cónyuge, descendientes o adoptados y colaterales, por
consanguinidad hasta el tercer grado inclusive, de la persona donante.

f) Que la persona adquirente mantenga lo adquirido y cumpla los requisitos de la exención del impuesto
sobre el patrimonio durante los cinco años siguientes al devengo del impuesto [...].

g) Que la empresa individual o la entidad viniera ejerciendo efectivamente las actividades de su objeto
social durante un período superior a los dos años anteriores al devengo del impuesto.

Todas son condiciones acumulativas («siempre que concurran las siguientes condiciones»). La primera
(a) es una disyunción: «65 años o más **o** incapacidad permanente absoluta o de gran invalidez». La
letra b) se entrega resuelta en el booleano `donor_ceased_director_functions_within_one_year` —el texto
solo obliga a cesar «si la persona donante viene ejerciendo funciones de dirección», y la «mera
pertenencia al consejo de administración» no cuenta como dirección—, y la letra f) en
`donee_keeps_assets_and_exemption_five_years` junto con el parentesco de la letra e) en
`donee_relationship_within_allowed_degrees`. La proporcionalidad del párrafo cuarto de la letra d)
(exención solo parcial) se transporta como fracción en `[0, 1]`
—`wealth_tax_business_exemption_fraction`: `1` es la exención plena y un valor intermedio el derecho
parcial, que reduce el 99 % «en la misma proporción»—, no como un booleano («ADR 038» §2).

## 2. Cuentas a mano

### 2.1 Art. 8.Tres — 95 % de la donación del devengo

| Donación | Cadena exacta | Reducción |
| ---: | :--- | ---: |
| $0.00 | 0,00 × 95 % = 0,00 | $0.00 |
| $10,000.00 | 10.000,00 × 0,95 = 9.500,00 | $9,500.00 |
| $40,000.00 | 40.000,00 × 0,95 = 38.000,00 | $38,000.00 |
| $59,999.99 | 59.999,99 × 0,95 = 56.999,9905 → 56.999,99 | $56,999.99 |
| $60,000.00 | 60.000,00 × 0,95 = 57.000,00 | $57,000.00 |

El importe por encima del límite no tiene reducción parcial: con $60,000.01 la reducción es $0.00.

### 2.2 Art. 8.Cuatro — 99 % del valor de adquisición

| Valor de adquisición | Cadena exacta | Reducción |
| ---: | :--- | ---: |
| $0.00 | 0,00 × 99 % = 0,00 | $0.00 |
| $0.01 | 0,01 × 0,99 = 0,0099 → 0,01 | $0.01 |
| $29,999.99 | 29.999,99 × 0,99 = 29.699,9901 → 29.699,99 | $29,699.99 |
| $30,000.00 | 30.000,00 × 0,99 = 29.700,00 | $29,700.00 |
| $30,000.01 | 30.000,01 × 0,99 = 29.700,0099 → 29.700,01 | $29,700.01 |
| $59,999.99 | 59.999,99 × 0,99 = 59.399,9901 → 59.399,99 | $59,399.99 |
| $60,000.00 | 60.000,00 × 0,99 = 59.400,00 | $59,400.00 |
| $60,000.01 | 60.000,01 × 0,99 = 59.400,0099 → 59.400,01 | $59,400.01 |
| $100,000.00 | 100.000,00 × 0,99 = 99.000,00 | $99,000.00 |

### 2.2 bis Art. 8.Cuatro.d), párrafo cuarto — el 99 % aplicado «en la misma proporción»

«En caso de que tan solo se tenga derecho parcial a la exención regulada en el número 8 del artículo 4
de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio, también será de aplicación, en la
misma proporción, esta reducción» (`:1008`). Con la fracción `f` en `[0, 1]` la magnitud compuesta es
**0,99 × f × valor**, que se arrastra en `decimal` y se convierte a `money` una sola vez (ADR 003
§3.c.2 y §3.d; ADR 038 §2). La columna de la derecha es el error que el caso discrimina: aplicar el
99 % entero como si la exención fuera plena.

| `f` | Valor de adquisición | Cadena exacta en `decimal` | Reducción | 99 % sin la fracción |
| ---: | ---: | :--- | ---: | ---: |
| 1 | $100,000.00 | 0,99 × 1 × 100.000,00 = 99.000,00 | $99,000.00 | 99.000,00 |
| 0,5 | $100,000.00 | 0,99 × 0,5 × 100.000,00 = 49.500,00 | $49,500.00 | 99.000,00 |
| 0,5 | $10,000.01 | 0,99 × 0,5 × 10.000,01 = 4.950,00495 → 4.950,00 | $4,950.00 | 9.900,01 |
| 0,25 | $29,999.99 | 0,99 × 0,25 × 29.999,99 = 7.424,997525 → 7.425,00 | $7,425.00 | 29.699,99 |
| 0,0001 | $100,000.00 | 0,99 × 0,0001 × 100.000,00 = 9,90 | $9.90 | 99.000,00 |
| 0 | $0.01 | 0,99 × 0 × 0,01 = 0,00 | $0.00 | 0,01 |

Tres precisiones que sostienen los esperados:

1. **La fila de 0,5 con 10.000,01 discrimina el redondeo único.** Encadenando dos redondeos de `money`
   (0,99 × 10.000,01 = 9.900,0099 → 9.900,01; y 9.900,01 × 0,5 = 4.950,005 → 4.950,01 con la mitad al
   alza) saldría `$4,950.01`; la cadena exacta en `decimal`, redondeada una sola vez, da `$4,950.00`.
   Es la comprobación de ADR 003 §3.d sobre una magnitud de dos factores.
2. **La fila de 0,25 redondea hacia arriba**: 7.424,997525 tiene el tercer decimal a 7, de modo que el
   céntimo sube a `$7,425.00` y no se trunca.
3. **Cualquier fracción positiva abre la reducción** (ADR 038 §2: la letra d) leída con su párrafo
   cuarto), y solo `f = 0` la cierra: con 10.000 de los 100.000,00 exentos, la reducción es 9,90 y no
   99.000,00. La fracción `0` con base de un céntimo da `$0.00`, que es el par exacto del caso
   `..._FB_Value_One_Cent_0_01` (misma base, fracción 1: `$0.01`).

### 2.3 Art. 8.Tres.e) — vencimiento de los seis meses (`Date.add_round_down`)

| Primera donación | Vencimiento | Cadena |
| :--- | :--- | :--- |
| 2026-01-15 | 2026-07-15 | el día 15 existe en julio: no hay redondeo |
| 2026-01-31 | 2026-07-31 | julio tiene 31: no hay redondeo |
| 2026-07-01 | 2027-01-01 | enero tiene 1: no hay redondeo |
| 2026-08-31 | 2027-02-28 | febrero de 2027 tiene 28 días: el día 31 no existe y el plazo expira «el último del mes» (art. 5.1 CC, ADR 003 §2.2) |
| 2024-02-29 | 2024-08-29 | agosto tiene 29: no hay redondeo (año bisiesto: el 29 de febrero es un día real) |

## 3. Fronteras y clases de entrada cubiertas

| Frontera del ticket | `u − 0,01` / `u − 1` | `u` | `u + 0,01` / `u + 1` |
| :--- | :--- | :--- | :--- |
| $0 (importe de la donación) | caso negativo: `-$2,000.00` → $0.00 | `$0.00` → $0.00 | `$0.01` → $0.00 con la escritura incumplida |
| $60,000.00 (art. 8.Tres.b) | 59.999,99 → cumple ($56,999.99) | 60.000,00 → cumple ($57,000.00) | 60.000,01 → no cumple ($0.00) |
| $60,000.00 acumulado | 40.000,00 + 19.999,99 = 59.999,99 → cumple ($38,000.00) | 40.000,00 + 20.000,00 = 60.000,00 → cumple ($38,000.00) | 40.000,00 + 20.000,01 = 60.000,01 → no cumple ($0.00) |
| $30,000.00 (art. 8.Tres.c) | 29.999,99 → cumple ($9,500.00) | 30.000,00 → cumple ($9,500.00) | 30.000,01 → no cumple ($0.00) |
| 35 años (art. 8.Tres.a) | 34 años → cumple ($9,500.00) | 35 años → no cumple ($0.00) | 36 años → no cumple ($0.00) |
| 65 años (art. 8.Cuatro.a) | 64 años → no cumple ($0.00) | 65 años → cumple ($99,000.00) | 66 años → cumple ($99,000.00) |
| 6 meses (art. 8.Tres.e) | 2027-02-28, último día del plazo → cumple | — | 2027-03-01 → fuera ($0.00); y 2026-01-15, mismo día que la donación, fuera ($0.00) |
| $29,999.99 / $30,000.00 / $30,000.01 como valor del art. 8.Cuatro | 29.699,99 | 29.700,00 | 29.700,01 |
| $59,999.99 / $60,000.00 / $60,000.01 como valor del art. 8.Cuatro | 59.399,99 | 59.400,00 | 59.400,01 |
| 95 % (art. 8.Tres) | — | 10.000,00 → 9.500,00 exactos | — |
| 99 % (art. 8.Cuatro) | — | 100.000,00 → 99.000,00 exactos | — |
| Fracción de la exención del art. 4.8 LIP (art. 8.Cuatro.d, párrafo cuarto) | `0` → no hay derecho: la reducción no procede (`$0.00`, también con base de 0,01) | `0,5` → 49.500,00 y 4.950,00; `0,25` → 7.425,00; `0,0001` → 9,90 | `1` → exención plena: 99.000,00 con base de 100.000,00 (§6.10) |
| 1 año, 2 años y 5 años (art. 8.Cuatro b, c, f, g) | no ejercitables como fecha: entran como booleanos ya resueltos por el llamador (`donor_ceased_director_functions_within_one_year`, `management_centre_kept_five_years`, `donee_keeps_assets_and_exemption_five_years`, `business_activity_period_over_two_years`); ver §6.8 | no ejercitables | no ejercitables |

| Clase de entrada declarada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | `donation_amount = -$2,000.00` (art. 8.Tres: la reducción se acota en $0.00), `previous_donations_to_same_donee_amount = -$1,000.00` (el acumulado sigue dentro del límite: 40.000,00 − 1.000,00 = 39.000,00) y `donated_business_acquisition_value = -$50,000.00` (art. 8.Cuatro: acotado en $0.00) |
| `boundary_dates` | fin de mes `\|2026-01-31\|`, `\|2026-07-31\|`, `\|2026-08-31\|`, `\|2027-02-28\|`, `\|2026-12-31\|` y 29 de febrero bisiesto `\|2024-02-29\|` |

`zero_divisor` no lo declara el ticket (ningún campo del contrato es un divisor) y
`empty_and_singleton_list` tampoco: ningún `input` de los dos ámbitos es una lista.

## 4. Cadena de excepciones y casos de lectura

El precepto no encadena `label`/`exception` entre apartados: todos los requisitos del art. 8.Tres son
acumulativos sobre un único derecho, y el único supuesto que **prevalece** sobre otro es la excepción de
la segunda frase del apartado e), que reabre el caso de la donación posterior a la compra cuando hay
precio aplazado o financiación ajena. Se prueba en dos direcciones:

- sin la excepción (`donation_paid_pending_price_or_third_party_financing = false`) una adquisición
  anterior a la donación **no** da derecho
  (`Test_Oracle_Galicia_W5ISDGA02_FH_Purchase_Before_Donation_No_Financing_0_00`);
- con la excepción la misma compra anterior **sí** da derecho
  (`Test_Oracle_Galicia_W5ISDGA02_FH_Purchase_Before_Donation_Deferred_Price_9500_00`), pero la
  excepción no borra el plazo de seis meses
  (`Test_Oracle_Galicia_W5ISDGA02_FH_Financing_But_Beyond_Deadline_0_00`).

## 5. Contrato de los ámbitos probados

`Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction` recibe los trece
campos de la `catala-metadata` congelada y publica `first_home_donation_reduction_applies` y
`first_home_donation_reduction`. `Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction`
recibe los diez campos y publica `family_business_reduction_applies` y `family_business_reduction`.

Los casos fijan los dos campos de salida cuando la lectura del texto los determina. Cuando el texto no
resuelve el valor del booleano de derecho —importe nulo o negativo, en que no hay base que reducir— se
fija solo el importe, y la duda queda abierta en el cierre JSON.

## 6. Casos

### 6.1 Art. 8.Tres.a) — edad del donatario y las dos ramas

Valores de referencia del resto de requisitos en los casos de este apartado: donación de 10.000,00,
ninguna donación anterior, renta del donatario 20.000,00, escritura pública y declaración simultánea
otorgadas, primera donación el |2026-01-15|, vivienda adquirida el |2026-03-01| —dentro de los seis
meses, cuyo vencimiento es |2026-07-15|—, vivienda en Galicia y sin precio aplazado ni financiación
ajena.

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Base_Age_30_First_Home_9500_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Base_Age_30_First_Home_9500_00:
  # Caso base del art. 8.Tres: todos los requisitos cumplidos con un donatario de 30 años y primera
  # vivienda habitual. 10.000,00 × 95 % = 9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Age_34_First_Home_9500_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Age_34_First_Home_9500_00:
  # u − 1 del umbral de 35 años: 34 < 35, «menor de 35 años» (art. 8.Tres.a) con primera vivienda
  # habitual → 10.000,00 × 95 % = 9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 34
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Age_35_First_Home_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Age_35_First_Home_0_00:
  # u del umbral de 35 años: 35 no es «menor de 35 años» (ADR 003 §1.1, el valor exacto queda fuera) y
  # no es víctima de violencia de género, así que la primera rama del art. 8.Tres.a) no se cumple.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 35
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Age_36_First_Home_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Age_36_First_Home_0_00:
  # u + 1 del umbral de 35 años: 36 años, ni menor de 35 ni víctima → sin derecho (art. 8.Tres.a).
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 36
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Age_30_Not_First_Home_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Age_30_Not_First_Home_0_00:
  # Art. 8.Tres.a), primera rama: «debe tratarse de la adquisición de su primera vivienda habitual».
  # 30 años con una vivienda que no es la primera → sin derecho.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals false
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Victim_40_No_Other_Home_9500_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Victim_40_No_Other_Home_9500_00:
  # Art. 8.Tres.a), segunda rama: mujer víctima de violencia de género de 40 años y sin otra vivienda
  # en propiedad. El texto no le exige que la vivienda sea la primera, y la naturaleza de la vivienda
  # es indiferente: 10.000,00 × 95 % = 9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 40
  definition result.donee_is_gender_violence_victim equals true
  definition result.home_is_donee_first_habitational_home equals false
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Victim_40_Owns_Another_Home_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Victim_40_Owns_Another_Home_0_00:
  # Art. 8.Tres.a), segunda rama: víctima de violencia de género, pero «no debe ser titular de otra
  # vivienda». Titular de otra vivienda → sin derecho.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 40
  definition result.donee_is_gender_violence_victim equals true
  definition result.home_is_donee_first_habitational_home equals false
  definition result.donee_owns_another_home equals true
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Young_Victim_No_Other_Home_9500_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Young_Victim_No_Other_Home_9500_00:
  # Discriminador de la lectura disyuntiva del art. 8.Tres.a): 30 años y la vivienda no es la primera
  # (primera rama incumplida), pero es víctima sin otra vivienda (segunda rama cumplida) → 9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals true
  definition result.home_is_donee_first_habitational_home equals false
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Young_Victim_Owns_Another_Home_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Young_Victim_Owns_Another_Home_0_00:
  # Ninguna de las dos ramas se cumple: 30 años pero la vivienda no es la primera, y es víctima pero
  # ya es titular de otra vivienda → art. 8.Tres.a) incumplido, 0,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals true
  definition result.home_is_donee_first_habitational_home equals false
  definition result.donee_owns_another_home equals true
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

### 6.2 Art. 8.Tres.b) — límite único de 60.000 euros

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Limit_59999_99_56999_99:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Limit_59999_99_56999_99:
  # u − 0,01 del límite: 59.999,99 «no sobrepasa» los 60.000 euros → cabe la reducción.
  # 59.999,99 × 0,95 = 56.999,9905 → 56.999,99 (un solo redondeo).
  definition result.donation_amount equals $59,999.99
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $56,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Limit_60000_00_57000_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Limit_60000_00_57000_00:
  # u del límite: 60.000,00 exactos no sobrepasan los 60.000 euros (ADR 003 §1.1, el valor exacto
  # queda dentro). 60.000,00 × 95 % = 57.000,00.
  definition result.donation_amount equals $60,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $57,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Limit_60000_01_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Limit_60000_01_0_00:
  # u + 0,01 del límite: 60.000,01 sobrepasa los 60.000 euros. Art. 8.Tres.b), último inciso: «no
  # habrá derecho a reducción alguna», sin reducción parcial de los primeros 60.000.
  definition result.donation_amount equals $60,000.01
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Successive_40000_19999_99_38000_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Successive_40000_19999_99_38000_00:
  # Límite acumulado (u − 0,01): 40.000,00 + 19.999,99 = 59.999,99 no sobrepasa los 60.000. La
  # reducción se aplica a la base de esta donación (art. 9.1.b): 40.000,00 × 95 % = 38.000,00.
  definition result.donation_amount equals $40,000.00
  definition result.previous_donations_to_same_donee_amount equals $19,999.99
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $38,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Successive_40000_20000_38000_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Successive_40000_20000_38000_00:
  # Límite acumulado (u): «Este límite es único y se aplica [...] en el caso de donaciones
  # sucesivas». 40.000,00 + 20.000,00 = 60.000,00 exactos → cabe. Reducción de esta donación:
  # 40.000,00 × 95 % = 38.000,00.
  definition result.donation_amount equals $40,000.00
  definition result.previous_donations_to_same_donee_amount equals $20,000.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $38,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Successive_40000_20000_01_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Successive_40000_20000_01_0_00:
  # Límite acumulado (u + 0,01): 40.000,00 + 20.000,01 = 60.000,01 lo sobrepasa → ninguna reducción,
  # aunque la donación del devengo sea de solo 40.000,00.
  definition result.donation_amount equals $40,000.00
  definition result.previous_donations_to_same_donee_amount equals $20,000.01
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Successive_Negative_Previous_38000_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Successive_Negative_Previous_38000_00:
  # negative_money en el acumulado: no existen donaciones anteriores negativas, pero el contrato
  # recibe un `money` sin acotar y la suma se conserva con su signo (ADR 003 §4.1): 40.000,00 −
  # 1.000,00 = 39.000,00, muy por debajo del límite → 40.000,00 × 95 % = 38.000,00.
  definition result.donation_amount equals $40,000.00
  definition result.previous_donations_to_same_donee_amount equals -$1,000.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $38,000.00
```

### 6.3 Art. 8.Tres.c) — límite de 30.000 euros del donatario

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Income_29999_99_9500_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Income_29999_99_9500_00:
  # u − 0,01 del límite de renta: 29.999,99 «no es superior a 30.000 euros» → cabe la reducción;
  # 10.000,00 × 95 % = 9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $29,999.99
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Income_30000_00_9500_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Income_30000_00_9500_00:
  # u del límite de renta: 30.000,00 exactos no son superiores a 30.000 euros (ADR 003 §1.1) →
  # 10.000,00 × 95 % = 9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $30,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Income_30000_01_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Income_30000_01_0_00:
  # u + 0,01 del límite de renta: 30.000,01 «es superior a 30.000 euros» → art. 8.Tres.c)
  # incumplido, sin reducción.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $30,000.01
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

### 6.4 Art. 8.Tres.d) — escritura pública y declaración simultánea

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_No_Public_Deed_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_No_Public_Deed_0_00:
  # Art. 8.Tres.d): «La donación ha de formalizarse en escritura pública». Sin escritura, sin derecho
  # aunque todo lo demás se cumpla.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals false
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Not_Simultaneous_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Not_Simultaneous_0_00:
  # Art. 8.Tres.d), último inciso: «Esta declaración de voluntad habrá de ser simultánea a la
  # donación». Declaración no simultánea → sin derecho.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals false
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

### 6.5 Art. 8.Tres.e) — vivienda en Galicia, plazo de seis meses y precio aplazado

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Home_Outside_Galicia_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Home_Outside_Galicia_0_00:
  # Art. 8.Tres.e): la vivienda ha de estar «ubicada en Galicia». Fuera de Galicia → sin derecho.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals false
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Acquisition_Absent_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Acquisition_Absent_0_00:
  # Art. 8.Tres.e): «deberá adquirir una vivienda [...] en los seis meses siguientes». Sin fecha de
  # adquisición no se acredita el requisito → sin derecho.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Absent
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Deadline_2026_07_31_Last_Day_9500_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Deadline_2026_07_31_Last_Day_9500_00:
  # boundary_dates: primera donación el fin de mes |2026-01-31|; seis meses después el día 31 existe
  # en julio, así que el vencimiento es |2026-07-31| y el último día del plazo se incluye
  # (ADR 003 §2.1). Adquirir ese día cumple: 10.000,00 × 95 % = 9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals Present content |2026-07-31|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Deadline_2026_08_01_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Deadline_2026_08_01_0_00:
  # Un día después del vencimiento |2026-07-31|: |2026-08-01| queda fuera de «los seis meses
  # siguientes» → sin derecho.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals Present content |2026-08-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Deadline_2027_02_28_Last_Day_9500_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Deadline_2027_02_28_Last_Day_9500_00:
  # boundary_dates con redondeo a fin de mes: primera donación |2026-08-31|; seis meses después el día
  # 31 no existe en febrero de 2027, así que el plazo expira el último día de febrero, |2027-02-28|
  # (art. 5.1 CC, ADR 003 §2.2). Adquirir ese día cumple: 9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.home_acquisition_date equals Present content |2027-02-28|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Deadline_2027_03_01_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Deadline_2027_03_01_0_00:
  # El día siguiente al vencimiento redondeado |2027-02-28|: |2027-03-01| queda fuera del plazo de
  # seis meses → sin derecho.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.home_acquisition_date equals Present content |2027-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Acquisition_Month_End_2026_12_31_9500_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Acquisition_Month_End_2026_12_31_9500_00:
  # boundary_dates: primera donación |2026-07-01|, vencimiento |2027-01-01|; la adquisición el último
  # día del año |2026-12-31| está dentro del plazo → 9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-07-01|
  definition result.home_acquisition_date equals Present content |2026-12-31|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Leap_2024_08_29_Last_Day_9500_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Leap_2024_08_29_Last_Day_9500_00:
  # boundary_dates con 29 de febrero bisiesto: primera donación |2024-02-29|; seis meses después el
  # día 29 existe en agosto de 2024, así que el vencimiento es |2024-08-29| (ADR 003 §2.2). Adquirir
  # ese día cumple → 9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2024-02-29|
  definition result.home_acquisition_date equals Present content |2024-08-29|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Leap_2024_08_30_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Leap_2024_08_30_0_00:
  # Un día después del vencimiento bisiesto |2024-08-29|: |2024-08-30| ya está fuera de los seis
  # meses → sin derecho.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2024-02-29|
  definition result.home_acquisition_date equals Present content |2024-08-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Same_Day_As_Donation_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Same_Day_As_Donation_0_00:
  # Disyunción del día inicial (ADR 003 §2.1): «en los seis meses siguientes a la donación» es un
  # plazo de meses contado de fecha a fecha, así que la adquisición en el mismo día de la donación
  # queda fuera de la ventana (inicio excluido) → sin derecho.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-01-15|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Purchase_Before_Donation_No_Financing_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Purchase_Before_Donation_No_Financing_0_00:
  # Segunda frase del art. 8.Tres.e): «La reducción no se aplicará a donaciones de dinero posteriores
  # a la compra de la vivienda», salvo precio aplazado o financiación ajena. Compra del |2025-12-01|
  # anterior a la donación del |2026-01-15| y sin precio aplazado → sin derecho.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2025-12-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Purchase_Before_Donation_Deferred_9500_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Purchase_Before_Donation_Deferred_9500_00:
  # La misma compra anterior a la donación, ahora en el supuesto exceptuado: «adquisición con precio
  # aplazado o financiación ajena [...] el importe del dinero donado se destina al pago del precio
  # pendiente» → la reducción se aplica: 10.000,00 × 95 % = 9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2025-12-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals true
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Financing_But_Beyond_Deadline_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Financing_But_Beyond_Deadline_0_00:
  # La excepción del precio aplazado no suprime el plazo: el precepto se remite «al plazo, límites y
  # requisitos establecidos en los apartados anteriores». Adquisición del |2027-06-01| muy posterior
  # al vencimiento |2026-07-15| → sin derecho aunque haya financiación ajena.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2027-06-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals true
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

### 6.6 Art. 8.Tres — frontera de $0, importes negativos y un céntimo

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Donation_Zero_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Donation_Zero_0_00:
  # Frontera $0 del importe donado: una donación de 0,00 no tiene base que reducir, 0,00 × 95 % =
  # 0,00 (art. 8.Tres y art. 9.1.b). El booleano de derecho no se fija: ver §5.
  definition result.donation_amount equals $0.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Donation_One_Cent_No_Deed_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Donation_One_Cent_No_Deed_0_00:
  # Frontera $0,01 del importe donado, con el requisito de escritura incumplido para no depender del
  # redondeo de 0,01 × 95 % (que cae en el medio céntimo) → sin derecho, 0,00.
  definition result.donation_amount equals $0.01
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals false
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FH_Negative_Donation_Clamped_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_Oracle_Galicia_W5ISDGA02_FH_Negative_Donation_Clamped_0_00:
  # negative_money en el importe donado: entrada fuera de dominio (no existe una donación negativa),
  # pero el contrato recibe un `money` sin acotar. ADR 003 §4.1: la reducción se acota en $0,00 y
  # nunca devuelve −1.900,00.
  definition result.donation_amount equals -$2,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction = $0.00
```

### 6.7 Art. 8.Cuatro.a) — edad de la persona donante e incapacidad

Valores de referencia del resto de condiciones en los casos de este apartado: valor de adquisición
100.000,00, sin incapacidad, cese de funciones de dirección dentro del año, centro de gestión en
Galicia mantenido cinco años, exención del art. 4.8 de la Ley 19/1991 aplicable, parentesco admitido,
mantenimiento de lo adquirido cinco años y actividad ejercida más de dos años.

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Base_100000_99000_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Base_100000_99000_00:
  # Caso base del art. 8.Cuatro: todas las condiciones concurrentes con un donante de 70 años.
  # 100.000,00 × 99 % = 99.000,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $99,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Donor_Age_64_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Donor_Age_64_0_00:
  # u − 1 del umbral de 65 años: 64 años no son «65 años o más» y no hay incapacidad → art. 8.Cuatro.a)
  # incumplido, 0,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Donor_Age_65_99000_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Donor_Age_65_99000_00:
  # u del umbral de 65 años: «tenga 65 años o más» incluye la edad exacta (ADR 003 §1.1) →
  # 100.000,00 × 99 % = 99.000,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $99,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Donor_Age_66_99000_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Donor_Age_66_99000_00:
  # u + 1 del umbral de 65 años: 66 años cumplen «65 años o más» → 99.000,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $99,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Donor_40_Permanent_Disability_99000_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Donor_40_Permanent_Disability_99000_00:
  # Art. 8.Cuatro.a), segunda rama: «o se encuentre en situación de incapacidad permanente en grado de
  # absoluta o grande invalidez». Donante de 40 años con incapacidad absoluta → 99.000,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 40
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $99,000.00
```

### 6.8 Art. 8.Cuatro b) a g) — cada condición por separado

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Donor_Keeps_Director_Functions_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Donor_Keeps_Director_Functions_0_00:
  # Art. 8.Cuatro.b): el donante que venía ejerciendo funciones de dirección debe dejar de ejercerlas
  # y de percibir remuneraciones en el plazo de un año. Si sigue ejerciendo, 0,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals false
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Management_Centre_Outside_Galicia_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Management_Centre_Outside_Galicia_0_00:
  # Art. 8.Cuatro.c): el centro principal de gestión o el domicilio fiscal debe estar «situado en
  # Galicia». Fuera de Galicia → 0,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals false
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Management_Centre_Not_Kept_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Management_Centre_Not_Kept_0_00:
  # Art. 8.Cuatro.c), segundo requisito: «y que se mantenga durante los cinco años siguientes a la
  # fecha del devengo». No mantenido → 0,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals false
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_No_Wealth_Tax_Exemption_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_No_Wealth_Tax_Exemption_0_00:
  # Art. 8.Cuatro.d): «les sea aplicable la exención regulada en el número 8 del artículo 4 de la Ley
  # 19/1991». Sin esa exención (ni siquiera parcial) → 0,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 0.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Relationship_Not_Allowed_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Relationship_Not_Allowed_0_00:
  # Art. 8.Cuatro.e): la adquisición ha de corresponder al cónyuge, descendientes o adoptados y
  # colaterales por consanguinidad hasta el tercer grado. Fuera de ese círculo → 0,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals false
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Assets_Not_Kept_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Assets_Not_Kept_0_00:
  # Art. 8.Cuatro.f): el adquirente debe mantener lo adquirido y cumplir los requisitos de la exención
  # durante los cinco años siguientes al devengo (salvo fallecimiento o pacto sucesorio, que el
  # contrato no transporta). No mantenerlo → 0,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals false
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Activity_Not_Over_Two_Years_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Activity_Not_Over_Two_Years_0_00:
  # Art. 8.Cuatro.g): «durante un período superior a los dos años anteriores al devengo». Ejercicio no
  # superior a dos años → 0,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals false
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

### 6.9 Art. 8.Cuatro — valor de adquisición: 99 %, fronteras y acotación en $0

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_29999_99_29699_99:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_29999_99_29699_99:
  # 29.999,99 × 0,99 = 29.699,9901 → 29.699,99 (un solo redondeo, ADR 003 §3.d).
  definition result.donated_business_acquisition_value equals $29,999.99
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $29,699.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_30000_00_29700_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_30000_00_29700_00:
  # 30.000,00 × 0,99 = 29.700,00 exactos.
  definition result.donated_business_acquisition_value equals $30,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $29,700.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_30000_01_29700_01:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_30000_01_29700_01:
  # 30.000,01 × 0,99 = 29.700,0099 → 29.700,01.
  definition result.donated_business_acquisition_value equals $30,000.01
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $29,700.01
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_59999_99_59399_99:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_59999_99_59399_99:
  # 59.999,99 × 0,99 = 59.399,9901 → 59.399,99.
  definition result.donated_business_acquisition_value equals $59,999.99
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $59,399.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_60000_00_59400_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_60000_00_59400_00:
  # 60.000,00 × 0,99 = 59.400,00 exactos.
  definition result.donated_business_acquisition_value equals $60,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $59,400.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_60000_01_59400_01:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_60000_01_59400_01:
  # 60.000,01 × 0,99 = 59.400,0099 → 59.400,01. El 60.000 del art. 8.Cuatro no es un límite de
  # valor: aquí es solo el punto donde se comprueba la aritmética del 99 %.
  definition result.donated_business_acquisition_value equals $60,000.01
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $59,400.01
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_Zero_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_Zero_0_00:
  # Frontera $0 del valor de adquisición: 0,00 × 99 % = 0,00 con todas las condiciones concurrentes.
  # El booleano de derecho no se fija: ver §5.
  definition result.donated_business_acquisition_value equals $0.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_One_Cent_0_01:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Value_One_Cent_0_01:
  # Frontera $0,01 del valor de adquisición: 0,01 × 0,99 = 0,0099 → 0,01 (redondeo a céntimos
  # alejándose de cero, ADR 003 §3.d).
  definition result.donated_business_acquisition_value equals $0.01
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Negative_Value_Clamped_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Negative_Value_Clamped_0_00:
  # negative_money en el valor de adquisición: entrada fuera de dominio. ADR 003 §4.1: la reducción
  # se acota en $0,00 y nunca devuelve −49.500,00.
  definition result.donated_business_acquisition_value equals -$50,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $0.00
```

### 6.10 Art. 8.Cuatro.d), párrafo cuarto — la proporción del derecho parcial a la exención

Los casos de esta sección son los únicos de este fichero con una fracción de exención distinta de `1` y
`0`. La aritmética es la de §2.2 bis: **0,99 × f × valor**, en `decimal` y con una sola conversión a
`money` (ADR 003 §3.c.2 y §3.d). Todos los demás requisitos del art. 8.Cuatro quedan cumplidos, de modo
que lo único que varía respecto de los casos de §6.8 y §6.9 es la fracción.

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Exemption_Fraction_0_5_49500_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Exemption_Fraction_0_5_49500_00:
  # Art. 8.Cuatro.d), párrafo cuarto: con derecho a la mitad de la exención del art. 4.8 de la Ley
  # 19/1991, la reducción se aplica «en la misma proporción»: 0,99 × 0,5 × 100.000,00 = 49.500,00
  # exactos al céntimo. El 99 % entero habría dado 99.000,00: esa es la discriminación del caso.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 0.5
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $49,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Exemption_Fraction_0_5_Single_Rounding_4950_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Exemption_Fraction_0_5_Single_Rounding_4950_00:
  # Un solo redondeo (ADR 003 §3.d): 0,99 × 0,5 × 10.000,01 = 4.950,00495 → 4.950,00. La cadena de
  # dos redondeos de `money` daría 0,99 × 10.000,01 = 9.900,0099 → 9.900,01 y 9.900,01 × 0,5 =
  # 4.950,005 → 4.950,01: el céntimo de diferencia es lo que este caso discrimina.
  definition result.donated_business_acquisition_value equals $10,000.01
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 0.5
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $4,950.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Exemption_Fraction_0_25_Rounded_7425_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Exemption_Fraction_0_25_Rounded_7425_00:
  # Otra fracción intermedia, con redondeo al alza: 0,99 × 0,25 × 29.999,99 = 7.424,997525 →
  # 7.425,00 (tercer decimal 7). El 99 % entero habría dado 29.699,99.
  definition result.donated_business_acquisition_value equals $29,999.99
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 0.25
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $7,425.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Exemption_Fraction_0_0001_9_90:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Exemption_Fraction_0_0001_9_90:
  # Frontera de la fracción por arriba de cero: «cualquier grado de derecho a la exención» abre la
  # reducción (ADR 038 §2). Con una diezmilésima de exención sobre 100.000,00: 0,99 × 0,0001 ×
  # 100.000,00 = 9,90 exactos. El derecho no se presume (no hay 1 implícito) ni se redondea a cero.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 0.0001
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $9.90
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA02_FB_Exemption_Fraction_Zero_One_Cent_0_00:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_Oracle_Galicia_W5ISDGA02_FB_Exemption_Fraction_Zero_One_Cent_0_00:
  # Frontera de la fracción en 0, con la base positiva más pequeña: 0,99 × 0 × 0,01 = 0,00. Sin
  # derecho alguno a la exención del art. 4.8 no hay reducción ni sobre un céntimo, y la reducción
  # no procede (ADR 038 §2). Es el par exacto de `..._FB_Value_One_Cent_0_01`, que con la misma base
  # y fracción 1 da $0,01: lo único que cambia es la fracción.
  definition result.donated_business_acquisition_value equals $0.01
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 0.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

## 7. Resumen de cobertura

| Ámbito | Casos | Qué fija cada grupo |
| :--- | ---: | :--- |
| `GaliciaIsdFirstHomeDonationReduction` | 32 | dos ramas del art. 8.Tres.a) (10 casos, con 34/35/36 años), límite de 60.000 simple y acumulado (7), límite de renta de 30.000 (3), escritura y simultaneidad (2), vivienda en Galicia y plazo de seis meses con fin de mes, bisiesto y precio aplazado (10) |
| `GaliciaIsdFamilyBusinessReduction` | 31 | edad e incapacidad del donante (5, con 64/65/66 años), cada letra b) a g) por separado (7), aritmética del 99 % en las fronteras de 30.000 y 60.000 (9), $0, un céntimo y valor negativo (3), proporción del derecho parcial a la exención del art. 4.8 LIP con fracciones 0,5 (dos: una exacta y otra con el redondeo único), 0,25, 0,0001 y 0 (5) |

Los 63 escenarios son independientes: cada uno fija todas sus entradas y no comparte estado con otro.
