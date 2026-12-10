> Using Galicia_new_company_deductions

# Tests de frontera — W2-GA-07. Deducción por inversión en entidades nuevas o de reciente creación y por su financiación

Los umbrales en dinero del ticket —6.000, 9.000 y 20.000 euros— se prueban en `u-0.01`, `u` y
`u+0.01`, y las bases de las dos deducciones en `$0` y `$0.01`. Los tres umbrales cortan el
resultado por arriba con `Money.min`, de modo que su `u+0.01` no es alcanzable como importe final:
se prueba sobre el producto sin tope, que el límite devuelve al importe legal. El de 6.000 euros es
el tope del art. 5.Nueve.1 y se prueba sobre bases de 30 %; el de 9.000 es el del incremento del
15 % del art. 5.Nueve.2, que solo existe cuando concurre una circunstancia del número 2 y por eso se
prueba con `innovative_technology_or_university_entity` en `true` y se contrasta con el mismo
importe en `false`; y el de 20.000 es el límite conjunto del art. 5.Diez.1, que se prueba sobre la
suma de las dos cantidades.

Los dos umbrales de porcentaje del ticket —el 1 % y el 40 % de participación del art. 5.Nueve.1.a) y
del art. 5.Diez.1.a)— **no se pueden ejercitar como importes en este contrato**: el Planner agrupa
todos los requisitos del artículo en el hecho `participation_and_entity_requirements_met`, que el
llamador certifica (banda de participación entre el 1 % y el 40 %, domicilio y actividad en Galicia,
persona ocupada, tres años de mantenimiento y escritura pública). La frontera de la banda se prueba
como lo trata el módulo, es decir, con el hecho en sus dos estados: sin el requisito no hay
deducción y con él la deducción se calcula completa.

La clase de entrada del ticket es `zero_divisor`. El contrato congelado no tiene ningún divisor —no
hay prorrateo entre cotitulares, ni meses, ni listas—, así que la cobertura es la de las bases a
`$0`, que es el único cero que puede llegar a un producto, más su punto `$0.01`.

Los importes esperados están calculados a mano desde los arts. 5.Nueve y 5.Diez del Decreto
Legislativo 1/2011, sin ejecutar el módulo. Cada porcentaje es un producto único y su tope se aplica
después con `Money.min`, de modo que el redondeo de la conversión a céntimos es único por importe
legal (ADR 003 §3.d.1).

## Artículo 5.Nueve. Deducción por inversión en entidades nuevas o de reciente creación

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Sin_Requisitos:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Sin_Requisitos:
  definition result.investment_deduction_base equals $100,000
  # Sin los requisitos de las letras a) a d) del número 1 no hay deducción, aunque la base sea
  # enorme y concurra la circunstancia del 15 %.
  definition result.participation_and_entity_requirements_met equals false
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Base_Cero:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Base_Cero:
  # El cero de la base es el único divisor posible de la cadena (clase `zero_divisor`): ninguna
  # cantidad invertida no genera deducción.
  definition result.investment_deduction_base equals $0
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Base_Un_Centimo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Base_Un_Centimo:
  definition result.investment_deduction_base equals $0.01
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  # Primer punto positivo de la base: el 30 % de un céntimo son 0,003 y el redondeo único de la
  # conversión a `money` deja cero.
  assertion result.new_company_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Tope_Seis_Mil_U_Menos:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Tope_Seis_Mil_U_Menos:
  # u - 0.01 del tope de 6.000 euros: el 30 % de 19.999,97 son 5.999,99 y aún no llega al tope.
  definition result.investment_deduction_base equals $19,999.97
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $5,999.99
```

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Tope_Seis_Mil_U:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Tope_Seis_Mil_U:
  # u del tope de 6.000 euros: el 30 % de 20.000 son exactamente los 6.000 euros del límite.
  definition result.investment_deduction_base equals $20,000
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $6,000
```

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Tope_Seis_Mil_U_Mas:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Tope_Seis_Mil_U_Mas:
  # u + 0.01 del tope de 6.000 euros: el producto sin tope sería 6.000,01 y el límite lo devuelve a
  # 6.000. El resultado no puede pasar el límite legal, así que el punto superior del umbral se
  # prueba sobre el importe sin tope.
  definition result.investment_deduction_base equals $20,000.03
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $6,000
```

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Requisito_Certificado:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Requisito_Certificado:
  # Con el requisito certificado por el llamador —participación entre el 1 % y el 40 % y el resto
  # de las letras a) a d)— el 30 % de 10.000 son 3.000, muy por debajo del tope.
  definition result.investment_deduction_base equals $10,000
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $3,000
```

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Incremento_No_Concurre:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Incremento_No_Concurre:
  # La misma base que en el tope del 15 %, sin ninguna circunstancia de las letras a), b) y c) del
  # número 2: solo se aplica el 30 %, con su tope de 6.000 euros.
  definition result.investment_deduction_base equals $60,000
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $6,000
```

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Tope_Nueve_Mil_U_Menos:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Tope_Nueve_Mil_U_Menos:
  # Auditoría tanda 2: con las circunstancias del art. 5.Nueve.2 la deducción es
  # min(45 % × base, 9.000) (Manual de ayuda Renta 2025, Galicia 10.11.9); frontera en base 20.000.
  # u - 0.01 del tope del incremento: el 15 % de 59.999,93 son 8.999,99, que sumados a los 6.000
  # euros del tope del número 1 dan 14.999,99.
  definition result.investment_deduction_base equals $19,999.97
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $8,999.99
```

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Tope_Nueve_Mil_U:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Tope_Nueve_Mil_U:
  # Auditoría tanda 2: con las circunstancias del art. 5.Nueve.2 la deducción es
  # min(45 % × base, 9.000) (Manual de ayuda Renta 2025, Galicia 10.11.9); frontera en base 20.000.
  # u del tope del incremento: el 15 % de 60.000 son exactamente los 9.000 euros del límite.
  definition result.investment_deduction_base equals $20,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Tope_Nueve_Mil_U_Mas:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Tope_Nueve_Mil_U_Mas:
  # Auditoría tanda 2: con las circunstancias del art. 5.Nueve.2 la deducción es
  # min(45 % × base, 9.000) (Manual de ayuda Renta 2025, Galicia 10.11.9); frontera en base 20.000.
  # u + 0.01 del tope del incremento: el 15 % de 60.000,07 sería 9.000,01 y el límite lo devuelve a
  # 9.000, así que el total vuelve a ser 15.000. El incremento es una deducción adicional con su
  # propio tope: no eleva el de 6.000 euros del número 1.
  definition result.investment_deduction_base equals $20,000.03
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Redondeo_Unico_Porcentajes:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Redondeo_Unico_Porcentajes:
  # Una base con fracción de céntimo en los dos porcentajes: el 30 % de 333,33 son 99,999 y el 15 %
  # son 49,9995. Con un solo redondeo por importe legal el total es 100 + 50 = 150; encadenar
  # redondeos sobre un `money` intermedio daría otro importe.
  definition result.investment_deduction_base equals $333.33
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $150
```

## Artículo 5.Diez. Deducción por inversión y por su financiación

```catala
#[test]
declaration scope Test_W2GA07_Diez_Sin_Requisitos:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Sin_Requisitos:
  definition result.innovative_technology_or_university_entity equals false
  definition result.investment_deduction_base equals $100,000
  definition result.loaned_or_guaranteed_deduction_base equals $50,000
  # Sin los requisitos de las letras a) a e) del número 1 no hay deducción.
  definition result.participation_and_entity_requirements_met equals false
  assertion result.new_company_financing_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA07_Diez_Bases_Cero:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Bases_Cero:
  definition result.innovative_technology_or_university_entity equals false
  # Las dos cantidades a cero (clase `zero_divisor`): sin base no hay deducción.
  definition result.investment_deduction_base equals $0
  definition result.loaned_or_guaranteed_deduction_base equals $0
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA07_Diez_Base_Un_Centimo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Base_Un_Centimo:
  definition result.innovative_technology_or_university_entity equals false
  definition result.investment_deduction_base equals $0.01
  definition result.loaned_or_guaranteed_deduction_base equals $0
  definition result.participation_and_entity_requirements_met equals true
  # Primer punto positivo de la base: el 30 % de un céntimo son 0,003 y el redondeo único deja
  # cero.
  assertion result.new_company_financing_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA07_Diez_Solo_Inversion:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Solo_Inversion:
  definition result.innovative_technology_or_university_entity equals false
  # Art. 5.Diez.1.a): el 30 % de las cantidades invertidas, sin ninguna cantidad prestada.
  definition result.investment_deduction_base equals $10,000
  definition result.loaned_or_guaranteed_deduction_base equals $0
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $3,000
```

```catala
#[test]
declaration scope Test_W2GA07_Diez_Solo_Prestamo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Solo_Prestamo:
  definition result.innovative_technology_or_university_entity equals false
  # Art. 5.Diez.1.b): el 30 % de las cantidades prestadas o garantizadas, sin inversión.
  definition result.investment_deduction_base equals $0
  definition result.loaned_or_guaranteed_deduction_base equals $10,000
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $3,000
```

```catala
#[test]
declaration scope Test_W2GA07_Diez_Tope_Conjunto_U_Menos:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Tope_Conjunto_U_Menos:
  definition result.innovative_technology_or_university_entity equals false
  # u - 0.01 del límite conjunto de 20.000 euros: las dos cantidades suman 66.666,63 y su 30 % son
  # 19.999,99.
  definition result.investment_deduction_base equals $30,000
  definition result.loaned_or_guaranteed_deduction_base equals $36,666.63
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $19,999.99
```

```catala
#[test]
declaration scope Test_W2GA07_Diez_Tope_Conjunto_U:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Tope_Conjunto_U:
  definition result.innovative_technology_or_university_entity equals false
  # u del límite conjunto: las dos cantidades suman 66.666,66 y su 30 % son 19.999,998, que el
  # redondeo único lleva a 20.000, es decir, al límite exacto.
  definition result.investment_deduction_base equals $30,000
  definition result.loaned_or_guaranteed_deduction_base equals $36,666.66
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $20,000
```

```catala
#[test]
declaration scope Test_W2GA07_Diez_Tope_Conjunto_U_Mas:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Tope_Conjunto_U_Mas:
  definition result.innovative_technology_or_university_entity equals false
  # u + 0.01 del límite conjunto: las dos cantidades suman 66.666,70 y su 30 % serían 20.000,01,
  # que el límite devuelve a 20.000.
  definition result.investment_deduction_base equals $30,000.03
  definition result.loaned_or_guaranteed_deduction_base equals $36,666.67
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $20,000
```

```catala
#[test]
declaration scope Test_W2GA07_Diez_Redondeo_Unico_Sobre_La_Suma:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Redondeo_Unico_Sobre_La_Suma:
  definition result.innovative_technology_or_university_entity equals false
  # Las dos cantidades suman 2.000,02 y su 30 % son 600,006, que con un solo redondeo dan 600,01.
  # Redondear cada cantidad por separado (300,003 y 300,003) daría 600 en lugar de 600,01: la ley
  # describe una sola base con límite conjunto.
  definition result.investment_deduction_base equals $1,000.01
  definition result.loaned_or_guaranteed_deduction_base equals $1,000.01
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $600.01
```

## Art. 5.Diez.2: 45 % con límite independiente de 35.000 (auditoría tanda 2)

Manual práctico de Renta 2025 de la AEAT (Galicia): con las circunstancias del número 2 la
inversión en acciones deduce el 45 % con límite de 35.000 euros, «independiente del límite
general de 20.000 euros», que sigue aplicándose al préstamo o garantía al 30 %.

```catala
#[test]
declaration scope Test_W2GA07_Diez_Dos_Tope_35000_U_Menos:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction

scope Test_W2GA07_Diez_Dos_Tope_35000_U_Menos:
  # 77.777,75 × 45 % = 34.999,9875 → 34.999,99.
  definition result.investment_deduction_base equals $77,777.75
  definition result.loaned_or_guaranteed_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_financing_deduction = $34,999.99

#[test]
declaration scope Test_W2GA07_Diez_Dos_Tope_35000_U:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction

scope Test_W2GA07_Diez_Dos_Tope_35000_U:
  # 77.777,78 × 45 % = 35.000,001 → 35.000,00.
  definition result.investment_deduction_base equals $77,777.78
  definition result.loaned_or_guaranteed_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_financing_deduction = $35,000.00

#[test]
declaration scope Test_W2GA07_Diez_Dos_Tope_35000_U_Mas:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction

scope Test_W2GA07_Diez_Dos_Tope_35000_U_Mas:
  # 77.777,80 × 45 % = 35.000,01 → tope 35.000,00.
  definition result.investment_deduction_base equals $77,777.80
  definition result.loaned_or_guaranteed_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_financing_deduction = $35,000.00

#[test]
declaration scope Test_W2GA07_Diez_Dos_Con_Prestamo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction

scope Test_W2GA07_Diez_Dos_Con_Prestamo:
  # Inversión 100.000 al 45 % → tope 35.000; préstamo 10.000 al 30 % = 3.000 (límite general).
  definition result.investment_deduction_base equals $100,000.00
  definition result.loaned_or_guaranteed_deduction_base equals $10,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_financing_deduction = $38,000.00
```

## Saneamiento de la tanda 2B (ADR 003 §4.1) — bases negativas

Los tres importes de los arts. 5.Nueve y 5.Diez son deducciones en la cuota íntegra autonómica: un
importe negativo no minoraría la cuota, la aumentaría, y vencería además al tope positivo del precepto.
Las bases se acotan por abajo con `Money.max of $0` antes de multiplicarse y cada sumando del
art. 5.Diez se acota por separado, de modo que un préstamo o garantía negativo no resta de la inversión
en acciones.

```catala
#[test]
declaration scope Test_W2GA07_Nueve_Base_Negativa:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Base_Negativa:
  definition result.investment_deduction_base equals -$1,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  # 30 % de (-1.000) son -300,00 y el tope de 6.000 no llega a morder: la deducción es 0,00.
  assertion result.new_company_investment_deduction = $0.00

#[test]
declaration scope Test_W2GA07_Nueve_Base_Negativa_Innovadora:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_W2GA07_Nueve_Base_Negativa_Innovadora:
  definition result.investment_deduction_base equals -$1,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  # La rama del 45 % con tope de 9.000 también se acota: 0,45 × (-1.000) = -450,00 → 0,00.
  assertion result.new_company_investment_deduction = $0.00

#[test]
declaration scope Test_W2GA07_Diez_Inversion_Negativa:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Inversion_Negativa:
  definition result.investment_deduction_base equals -$1,000.00
  definition result.loaned_or_guaranteed_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  # 30 % de (-1.000) son -300,00: la deducción es 0,00 y no un importe que sume a la cuota.
  assertion result.new_company_financing_deduction = $0.00

#[test]
declaration scope Test_W2GA07_Diez_Prestamo_Negativo_Inversion_Positiva:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Prestamo_Negativo_Inversion_Positiva:
  definition result.investment_deduction_base equals $10,000.00
  definition result.loaned_or_guaranteed_deduction_base equals -$5,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  # La base prestada negativa no resta de la inversión: 30 % de 10.000 = 3.000,00 y no el 30 %
  # de (10.000 - 5.000) = 1.500,00.
  assertion result.new_company_financing_deduction = $3,000.00

#[test]
declaration scope Test_W2GA07_Diez_Ambas_Bases_Negativas:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Ambas_Bases_Negativas:
  definition result.investment_deduction_base equals -$1,000.00
  definition result.loaned_or_guaranteed_deduction_base equals -$2,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  # 30 % de (-1.000 - 2.000) daría -900,00; con las dos bases acotadas a 0,00 el resultado es 0,00.
  assertion result.new_company_financing_deduction = $0.00

#[test]
declaration scope Test_W2GA07_Diez_Dos_Prestamo_Negativo_Inversion_Positiva:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Dos_Prestamo_Negativo_Inversion_Positiva:
  definition result.investment_deduction_base equals $10,000.00
  definition result.loaned_or_guaranteed_deduction_base equals -$5,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  # Rama del número 2: 45 % de 10.000 = 4.500,00 con el tope de 35.000, más el 30 % de una base
  # prestada acotada a 0,00 = 4.500,00.
  assertion result.new_company_financing_deduction = $4,500.00

#[test]
declaration scope Test_W2GA07_Diez_Dos_Ambas_Bases_Negativas:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_W2GA07_Diez_Dos_Ambas_Bases_Negativas:
  definition result.investment_deduction_base equals -$1,000.00
  definition result.loaned_or_guaranteed_deduction_base equals -$2,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  # Los dos sumandos de la rama innovadora se acotan por separado: 0,00 + 0,00 = 0,00.
  assertion result.new_company_financing_deduction = $0.00
```
