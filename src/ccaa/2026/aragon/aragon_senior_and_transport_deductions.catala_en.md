> Module Aragon_senior_and_transport_deductions
> Using Fiscal_types

# Decreto Legislativo 1/2005 (Aragón) — Artículos 110-14 y 110-20. Deducción de la cuota íntegra autonómica para mayores de 70 años y deducción por adquisición de abonos de transporte público

Las dos deducciones de la cuota íntegra autonómica aragonesa que el ticket `W2-AR-10` agrupa: la
cantidad fija de 75 euros del contribuyente de 70 o más años (art. 110-14) y la deducción por los
gastos de abonos de transporte público con el límite de 50 euros (art. 110-20). Cada `scope` calcula
y publica su propio importe; la aplicación a la cuota líquida autonómica, las incompatibilidades y
su suma son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (norma de
Aragón del `sources/MANIFEST.json`, commit `b1bac943f0e5c237717b8bf1bf0cedca6b958352`) y, para la
fecha a la que se computan las circunstancias personales, de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006).

### Artículo 110-14. Deducción de la cuota íntegra autonómica para mayores de 70 años.

1\. Con efectos desde 1 de enero de 2014, los contribuyentes podrán deducirse de la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas la cantidad de 75 euros, siempre que cumplan los siguientes requisitos:

a) Que el contribuyente tenga 70 o más años de edad y obtenga rendimientos integrables en la base imponible general, siempre que no procedan exclusivamente del capital.

b) Que la cantidad resultante de la suma de la base imponible general y la base imponible del ahorro no sea superior a 35.000 euros en declaración conjunta y 23.000 euros en declaración individual.

- <small>Se añade por el art. 1.11 de la Ley 2/2014, de 23 de enero. [Ref. BOE-A-2014-1510](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-1510).</small>

### Artículo 110-20. Deducción por adquisición de abonos de transporte público.

Los contribuyentes que incurran en gastos para adquirir abonos de transporte público de carácter unipersonal y nominal, incluidas las cuotas para el uso de sistemas públicos de alquiler de bicicletas, podrán aplicar una deducción por el importe de dichos gastos, con el límite de 50 euros.

Esta deducción se podrá aplicar una vez entre en vigor el reglamento que establezca las condiciones de su acceso, control y comprobación.

- <small>Se añade por el art. 3.2 de la Ley 2/2016, de 28 de enero. [Ref. BOE-A-2016-2408](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-2408).</small>

### Artículo 61. Normas comunes para la aplicación del mínimo del contribuyente y por descendientes, ascendientes y discapacidad.

Para la determinación del importe de los mínimos a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, se tendrán en cuenta las siguientes normas:

1.ª Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por descendientes, ascendientes o discapacidad, respecto de los mismos ascendientes o descendientes, su importe se prorrateará entre ellos por partes iguales.

No obstante, cuando los contribuyentes tengan distinto grado de parentesco con el ascendiente o descendiente, la aplicación del mínimo corresponderá a los de grado más cercano, salvo que éstos no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros, en cuyo caso corresponderá a los del siguiente grado.

2.ª No procederá la aplicación del mínimo por descendientes, ascendientes o discapacidad, cuando los ascendientes o descendientes que generen el derecho a los mismos presenten declaración por este Impuesto con rentas superiores a 1.800 euros.

3.ª La determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de lo establecido en los artículos 57, 58, 59 y 60 de esta Ley, se realizará atendiendo a la situación existente en la fecha de devengo del Impuesto.

4.ª No obstante lo dispuesto en el apartado anterior, en caso de fallecimiento de un descendiente o ascendiente que genere el derecho al mínimo por descendientes o ascendientes, la cuantía será de 2.400 euros anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente.

5.ª Para la aplicación del mínimo por ascendientes, será necesario que éstos convivan con el contribuyente, al menos, la mitad del período impositivo o, en el caso de fallecimiento del ascendiente antes de la finalización de este, la mitad del período transcurrido entre el inicio del período impositivo y la fecha de fallecimiento.

- <small>Se modifica por el art. 1.37 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica la norma 4, con efectos desde 1 de enero de 2011, por el art. 61.5 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).</small>

- <small>Se modifica la norma 4, con vigencia exclusiva para el ejercicio 2010 por el art. 67.5 de la Ley 26/2009, de 23 de diciembre. [Ref. BOE-A-2009-20765](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20765)</small>

- <small>Se modifica la norma 4, con vigencia exclusiva para el ejercicio 2009 por el art. 66.5 de la Ley 2/2008, de 23 de diciembre. [Ref. BOE-A-2008-20744](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-20744)</small>

- <small>Se modifica la norma 4, con vigencia exclusiva para el ejercicio 2008 por el art. 66.5 de la Ley 51/2007, de 28 de diciembre. [Ref. BOE-A-2007-22295](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-22295)</small>

## Decisiones de modelado

1. **Los requisitos del art. 110-14 son derecho a la deducción, no datos del cálculo.** Las letras
   a) y b) condicionan la deducción entera, no un tramo de su importe, así que el `scope` declara una
   regla general de `$0` y una `exception` con la conjunción de los requisitos, sin condiciones
   negativas en la regla general (`AGENTS.md` §1.2 y ADR 003 §4.3). Una sola excepción basta porque el
   texto no establece prelación entre las letras: se exigen todas a la vez. El importe concedido es
   la cantidad fija literal del apartado 1 («la cantidad de 75 euros»), no un porcentaje ni un
   prorrateo, de modo que el `scope` no multiplica ni divide y no hay redondeo que discutir
   (ADR 003 §3.b).
2. **«70 o más años» es `completed_age >= 70`,** con la edad de `Fiscal_types.CompletedAge` a la
   fecha de devengo que entrega `accrual_date` (art. 61.3.ª LIRPF, transcrito arriba). La letra a) no
   dice «más de 70» sino «70 o más», de manera que el séptimo decenio cumplido ya abre el derecho y
   la lectura estricta del ADR 002 no se plantea: el umbral pertenece al supuesto con derecho
   (ADR 003 §1.1 y §1.3).
3. **El límite de la letra b) se cierra por arriba con `<=` sobre la suma de las dos bases
   imponibles.** «No sea superior a» excluye solo el exceso, así que 23.000,00 y 35.000,00 euros
   exactos siguen teniendo derecho; la modalidad de tributación elige entre los dos límites y se
   recibe como `Fiscal_types.FilingMode`. La suma se hace con las bases tal como llegan, conservando
   su signo: el art. 110-14 no manda recortar ninguna base a `$0` y el ADR 003 §4.1 solo admite el
   recorte donde la ley lo dice o sobre la deducción misma, que aquí es una cantidad fija positiva.
4. **`obtains_employment_or_business_income` llega ya calificado por el llamador.** La letra a) exige
   «rendimientos integrables en la base imponible general, siempre que no procedan exclusivamente del
   capital», y el Manual de Renta concreta que el contribuyente ha de obtener algún rendimiento del
   trabajo y/o de actividades económicas. El desglose de rentas no pertenece a este artículo, así que
   el `scope` recibe el hecho y no lo reconstruye.
5. **`Money.min` para el límite de 50 euros del art. 110-20 y `Money.max` para el suelo en `$0`.**
   El artículo concede «el importe de dichos gastos, con el límite de 50 euros»: un único tope sobre
   un único importe, sin porcentajes ni prorrateos, y por tanto una sola operación sobre `money` y
   ningún redondeo encadenado (ADR 003 §3.b). El suelo `$0` es la regla de las deducciones en cuota:
   el importe de una minoración nunca es negativo, aunque el llamador entregue un gasto negativo
   fuera de dominio (ADR 003 §4.1).
6. **`deduction_in_force` separa la deducción inexistente de la deducción nula.** El párrafo segundo
   del art. 110-20 condiciona la aplicación de la deducción a la entrada en vigor del reglamento que
   fije «las condiciones de su acceso, control y comprobación», y el Manual de Renta 2025 no la
   incluye entre las deducciones de Aragón. Mientras el reglamento no esté en vigor el `scope`
   devuelve `$0` por una regla propia y etiquetada, no por falta de gasto, para que el integrador
   pueda distinguir las dos situaciones.

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/aragon.json`, huella
`70dc0e540abc40c214e540c02b64d8fddaa72870633ac2ac05a30591f9f8cb33`) se reproduce completa y sin
cambios.

```catala-metadata
declaration scope AragonOver70Deduction:
  # Art. 110-14.1: 75 euros para el contribuyente de 70 o más años con rendimientos integrables
  # en la base imponible general que no procedan exclusivamente del capital.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 110-14.1.a): hecho ya calificado por el llamador (Manual: algún rendimiento del trabajo
  # y/o de actividades económicas; las ganancias patrimoniales no derivadas de transmisión se
  # consideran rentas del capital).
  input obtains_employment_or_business_income content boolean
  # Art. 110-14.1.b): suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal income_limit_met content boolean
  output over_70_deduction content money

declaration scope AragonTransportPassDeduction:
  # Art. 110-20: importe de los gastos de abonos de transporte público unipersonales y nominales,
  # con el límite de 50 euros.
  input transport_pass_expenses content money
  # Art. 110-20, párrafo segundo: la deducción solo se aplica una vez en vigor el reglamento que
  # fije las condiciones de su acceso, control y comprobación. Es un dato del llamador: el
  # Manual de Renta 2025 no la incluye entre las deducciones de Aragón.
  input deduction_in_force content boolean
  internal maximum_deduction content money
  output transport_pass_deduction content money
```

```catala
scope AragonOver70Deduction:
  # Art. 110-14.1.a) con el art. 61.3.ª LIRPF (transcrito arriba): la edad se computa en años
  # cumplidos a la fecha de devengo (ADR 002 y ADR 003 §1.3).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 110-14.1.b): «no sea superior a 35.000 euros en declaración conjunta y 23.000 euros en
  # declaración individual». «No sea superior a» excluye solo el exceso, así que el límite exacto
  # conserva el derecho (`<=`, ADR 003 §1.1). Las dos bases entran con su signo: el artículo no
  # manda recortarlas y el ADR 003 §4.1 solo admite el suelo en la deducción.
  definition income_limit_met equals
    general_tax_base + savings_tax_base <=
      (if filing_mode = Joint then $35,000 else $23,000)

  # Regla general del art. 110-14: sin los requisitos de las letras a) y b) no hay deducción.
  label no_right_to_over_70_deduction_art_110_14
  definition over_70_deduction equals $0

  # Art. 110-14.1: «la cantidad de 75 euros» para el contribuyente de 70 o más años que obtenga
  # rendimientos integrables en la base imponible general que no procedan exclusivamente del capital
  # y cuya suma de bases imponibles no supere el límite de la letra b).
  label over_70_deduction_art_110_14
  exception no_right_to_over_70_deduction_art_110_14
  definition over_70_deduction
  under condition
    taxpayer_age >= 70
    and obtains_employment_or_business_income
    and income_limit_met
  consequence equals $75
```

```catala
scope AragonTransportPassDeduction:
  # Art. 110-20: «con el límite de 50 euros».
  definition maximum_deduction equals $50

  # Art. 110-20, párrafo segundo: la deducción solo se aplica una vez en vigor el reglamento que
  # fije las condiciones de su acceso, control y comprobación (nota 6).
  label transport_pass_deduction_not_in_force_art_110_20
  definition transport_pass_deduction equals $0

  # Art. 110-20, párrafo primero: el importe de los gastos de abonos de transporte público
  # unipersonales y nominales, con el tope de 50 euros y el suelo en `$0` de las deducciones en
  # cuota cuando el gasto llega negativo (ADR 003 §3.b y §4.1).
  label transport_pass_deduction_art_110_20
  exception transport_pass_deduction_not_in_force_art_110_20
  definition transport_pass_deduction
  under condition deduction_in_force
  consequence equals
    Money.max of $0, (Money.min of transport_pass_expenses, maximum_deduction)
```
