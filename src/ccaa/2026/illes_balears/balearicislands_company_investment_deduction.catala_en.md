> Module BalearicIslands_company_investment_deduction
> Using Fiscal_types

# W2-IB-13 — Deducción por inversión en acciones o participaciones sociales de nuevas entidades o de reciente creación (art. 7)

Deducción de la cuota íntegra autonómica de las Illes Balears por la adquisición de acciones, de
participaciones sociales o de aportaciones a sociedades de nueva creación o de reciente creación: el
30 por 100 de las cuantías invertidas, con un importe máximo de 6.000 euros por ejercicio, y el 50
por 100 con un máximo de 12.000 euros cuando la sociedad está participada por centros de
investigación o universidades. La deducción no se agota necesariamente en el ejercicio de la
inversión: el párrafo primero permite aplicarla en ese ejercicio y en los dos siguientes con el
mismo límite anual, así que el `scope` recibe cada inversión con su año y con la deducción ya
aplicada en ejercicios anteriores y publica el importe que corresponde al ejercicio consultado.

Texto literal copiado sin modificar de `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (norma
`CCAA_ILLES_BALEARS` del `sources/MANIFEST.json`, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), líneas 808 a 851: el artículo 7 completo, con sus tres
apartados. Se omiten las cuatro notas `<small>` de consolidación que cierran el artículo —son
comentarios del editor y no texto articulado, y su forma de cita Markdown (`> <small>…`) choca con la
directiva `>` con que Catala marca el módulo, igual que en `Andalucia_family_deductions` y en
`Aragon_adoption_and_first_child_deductions`—; el cuerpo del artículo se copia byte a byte. El
apartado 1 está en la redacción de la disposición final 4.15 de la Ley 11/2022, de 28 de diciembre,
y del apartado 2.b).5.º de la disposición final 2.8 de la Ley 13/2017, de 29 de diciembre; la última
modificación del artículo es la de la disposición final 3 de la Ley 5/2023, de 8 de marzo, que no
alcanza al apartado 1.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **La lista llega con una inversión por elemento y el `scope` publica el importe del ejercicio.**
   El párrafo primero permite aplicar la deducción «en el ejercicio en que se materialice la
   inversión y en los dos siguientes», de modo que el derecho sobrevive al ejercicio en que nace.
   Cada elemento entrega su `investment_year`, su `invested_amount`, la marca de participación de
   centros de investigación o universidades y la `deduction_applied_in_prior_years`; el arrastre del
   pendiente entre ejercicios y el orden de antigüedad que menciona el Manual de la AEAT son del
   llamador, que entrega la lista ya depurada (ADR 003 §4.2).
2. **La ventana de aplicación son el ejercicio de la inversión y los dos siguientes, y fuera de ella
   no hay deducción.** Un elemento con `investment_year` posterior a `tax_year` todavía no ha nacido
   y uno con `investment_year + 2` anterior a `tax_year` ya caducó: los dos aportan cero. La
   comparación se hace en años enteros porque la ley habla de ejercicios, no de fechas.
3. **El pendiente de cada inversión descuenta lo ya aplicado y nunca es negativo.** El porcentaje
   del precepto —30 o 50 por 100— se aplica sobre la cuantía invertida y del resultado se resta la
   deducción ya aplicada en ejercicios anteriores; el resultado se acota en cero por elemento
   (ADR 003 §4.1 y la nota de redondeo del fragmento), de modo que un llamador que entregue más
   deducción aplicada que la que corresponde deja el pendiente en cero y no resta a los demás
   sumandos.
4. **El tope de 12.000 euros no es independiente del de 6.000.** El párrafo cuarto concede 12.000
   euros por ejercicio y por contribuyente a las inversiones en sociedades participadas por centros
   de investigación o universidades, y el Manual de la AEAT, congelado para esta comunidad como
   D-IB-04, cierra la lectura de dos topes acumulables: cuando el contribuyente hace las dos clases
   de inversión «el límite máximo de deducción será de 12.000 euros». Por eso hay un solo tope
   agregado —12.000 euros si la lista trae alguna inversión de esa clase y 6.000 en otro caso— que
   se aplica a la suma, y una lista mixta nunca produce 18.000 euros.
5. **El tope se aplica a la suma ya compuesta, en `decimal`, y la conversión a `money` es única.**
   La cadena del porcentaje y del pendiente se arrastra en `decimal`, el tope anual se compara en
   `decimal` y la conversión a `money` se hace una sola vez al final (ADR 003 §3.d.1): el tope de
   6.000 o de 12.000 euros es un importe legal entero y no introduce fracción de céntimo, y aplicar
   el tope sumando a sumando daría un resultado distinto al de la AEAT.
6. **Los requisitos del apartado 2 son hechos acreditados del llamador, no entradas del `scope`.**
   La participación no superior al 40 por 100 del capital o de los derechos de voto, la forma
   societaria, el domicilio social y fiscal en las Illes Balears, la actividad económica sin gestión
   de patrimonio ni arrendamiento de inmuebles, la persona contratada a jornada completa, la
   constitución en los dos años anteriores a la ampliación, el mantenimiento de la plantilla, la
   cifra anual de negocio no superior a 2.000.000 de euros, la prohibición de funciones ejecutivas y
   de relación laboral, la escritura pública y el mantenimiento de las participaciones durante cuatro
   años son condiciones de derecho a la deducción que la `catala-metadata` congelada no recibe: el
   `scope` no las reconstruye ni las comprueba (ADR 003 §4.2), y una lista que las incumpla no es un
   dato de entrada válido.
7. **La pérdida del beneficio del apartado 3 no se modela aquí.** El apartado 3 obliga a devolver lo
   deducido con intereses de demora cuando se incumplen las letras a), c), e) y f) del apartado 2, es
   decir, regulariza ejercicios ya cerrados; este `scope` calcula el importe del ejercicio y no
   revisa ejercicios anteriores.
8. **La declaración conjunta no multiplica el tope dentro del `scope`.** El párrafo primero concede
   6.000 euros «por cada contribuyente de la unidad familiar que haya efectuado la inversión», de
   modo que el tope es por contribuyente y el `scope` calcula la deducción de uno solo: el llamador
   lo aplica una vez por cada declarante que haya invertido y suma los resultados.

## Texto literal

### Artículo 7. Deducción autonómica en concepto de inversión en la adquisición de acciones o de participaciones sociales o aportaciones sociales de nuevas entidades o de reciente creación.

1\. Se establece una deducción del 30 % de las cuantías invertidas durante el ejercicio en la adquisición de acciones, de participaciones sociales o de aportaciones obligatorias o voluntarias efectuadas por los socios como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades a que se refiere el apartado 2 siguiente. El importe máximo de esta deducción es de 6.000 euros por ejercicio. En el caso de declaración conjunta, el importe máximo de deducción es de 6.000 euros por cada contribuyente de la unidad familiar que haya efectuado la inversión. Esta deducción se aplicará en el ejercicio en que se materialice la inversión y en los dos siguientes con el límite de 6.000 euros anuales.

Cuando las inversiones se lleven a cabo en sociedades participadas por centros de investigación o universidades la deducción será del 50 % con un importe máximo de 12.000 euros por ejercicio y por contribuyente.

2\. Para que se pueda aplicar esta deducción será necesario cumplir los requisitos y las condiciones siguientes:

a) La participación conseguida por el contribuyente, computada juntamente con la del cónyuge o las personas unidas por razón de parentesco en línea directa o colateral, por consanguinidad o afinidad, hasta el tercer grado incluido, no podrá ser superior al 40 % del capital social de la sociedad objeto de la inversión o de los derechos de voto de la sociedad.

b) La entidad en que se materializará la inversión debe cumplir los siguientes requisitos:

1.º Debe tener naturaleza de sociedad anónima, sociedad limitada, sociedad anónima laboral, sociedad limitada laboral o sociedad cooperativa.

2.º Debe tener el domicilio social y fiscal en las Illes Balears.

3.º Debe desarrollar una actividad económica. A este efecto, no debe tener por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo previsto en el artículo 4, apartado 8, número Dos.a), de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio, ni dedicarse a la actividad de arrendamiento de inmuebles.

4.º Como mínimo, debe ocupar una persona domiciliada fiscalmente en las Illes Balears con un contrato laboral a jornada completa, dada de alta en el régimen general de la Seguridad Social y que no sea socia ni partícipe de la sociedad.

5.º En caso de que la inversión se haya realizado mediante una ampliación de capital, la sociedad debe haberse constituido en los dos años anteriores a la fecha de esta ampliación, a no ser que se trate de una empresa innovadora en materia de investigación y desarrollo que, de acuerdo con lo que establece la Orden ECC/1087/2015, de 5 de junio, por la que se regula la obtención del sello de pequeña y mediana empresa innovadora y se crea y regula el Registro de la Pequeña y Mediana Empresa Innovadora, tenga vigente este sello y esté inscrita en el citado registro.

6.º Debe mantener los puestos de trabajo. A este efecto, se considera que se mantienen los puestos de trabajo cuando se conserva la plantilla media total, en términos de personas por año que regula la normativa laboral, calculada así como prevé el artículo 102 de la Ley 27/2014, de 27 de noviembre, del impuesto sobre sociedades.

7.º La cifra anual de negocio de la entidad no puede superar el límite de 2.000.000 de euros, calculada así como prevé el artículo 101 de la Ley del impuesto sobre sociedades.

c) El contribuyente puede formar parte del consejo de administración de la sociedad en la que se ha materializado la inversión, pero, en ningún caso, puede llevar a cabo funciones ejecutivas ni de dirección en la misma. Tampoco puede mantener una relación laboral con la entidad objeto de la inversión.

d) Las operaciones en que sea aplicable la deducción se formalizarán en escritura pública, en la que se especificarán la identidad de los inversores y el importe de la inversión respectiva.

e) Las participaciones adquiridas se mantendrán en el patrimonio del contribuyente durante un período mínimo de cuatro años.

f) Los requisitos que establecen los puntos 2.º, 3.º, 4.º, 6.º y 7.º de la letra b) anterior, y el límite máximo de participación que establece la letra a), así como también la prohibición que contiene la letra c), deben cumplirse durante un período mínimo de cuatro años a contar desde la fecha de efectividad del acuerdo de ampliación de capital o de constitución de la entidad que origina el derecho a la deducción.

3\. El incumplimiento de los requisitos y las condiciones que establecen las letras a), c), e) y f) del apartado 2 anterior, comporta la pérdida del beneficio fiscal, y el contribuyente incluirá en la declaración del impuesto correspondiente al ejercicio en el que se ha producido el incumplimiento la parte del impuesto que se ha dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengados.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/illes_balears.json`, ticket
`W2-IB-13`, huella `71328af346ea6c357f12c5f9e7c575d0fc99729922659f166ec62da0ef0cacc7`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration structure BalearicIslandsCompanyInvestment:
  data investment_year content integer
  data invested_amount content money
  data university_or_research_center_participated content boolean
  data deduction_applied_in_prior_years content money

declaration scope BalearicIslandsCompanyInvestmentDeduction:
  # Art. 7.1, párrafo primero: «una deducción del 30 % de las cuantías invertidas durante el
  # ejercicio en la adquisición de acciones, de participaciones sociales o de aportaciones
  # obligatorias o voluntarias efectuadas por los socios como consecuencia de acuerdos de
  # constitución de sociedades o de ampliación de capital», y párrafo cuarto: «Cuando las
  # inversiones se lleven a cabo en sociedades participadas por centros de investigación o
  # universidades la deducción será del 50 % con un importe máximo de 12.000 euros por ejercicio
  # y por contribuyente».
  # La lista llega con una inversión por elemento y el ejercicio del hecho (la deducción se
  # aplica en el ejercicio de la inversión «y en los dos siguientes»), de modo que el scope
  # calcula el importe del año y el llamador arrastra las pendientes.
  input investments content list of BalearicIslandsCompanyInvestment
  input tax_year content integer
  # Art. 7.1, párrafos tercero y quinto: «Esta deducción se aplicará en el ejercicio en que se
  # materialice la inversión y en los dos siguientes con el límite de 6.000 euros anuales» y «La
  # deducción total aplicada no puede exceder de 6.000 euros por contribuyente». El límite de
  # 12.000 euros del párrafo cuarto «no es independiente del límite general de 6.000 euros»:
  # cuando el contribuyente hace las dos clases de inversión, «el límite máximo de deducción
  # será de 12.000 euros» (Manual de la AEAT).
  internal university_participation_present content boolean
  internal annual_cap content decimal
  internal pending_deduction_per_investment content list of decimal
  output company_investment_deduction content money
```

## Implementación

```catala
scope BalearicIslandsCompanyInvestmentDeduction:
  # Art. 7.1, párrafo cuarto: basta una inversión en una sociedad participada por centros de
  # investigación o universidades para que el contribuyente entre en el supuesto del 50 por 100 y
  # del tope de 12.000 euros. La marca de la clase la resuelve el llamador inversión a inversión.
  definition university_participation_present equals
    exists investment among investments such that
      investment.university_or_research_center_participated

  # Art. 7.1, párrafos primero, cuarto y quinto, con la lectura del Manual de la AEAT congelada en
  # el fragmento (D-IB-04): el tope de 12.000 euros no es independiente del de 6.000, así que hay
  # un solo tope agregado y una lista mixta no suma 18.000 euros. Los dos importes son legales y
  # enteros, en `decimal` para que la cadena se convierta a `money` una sola vez (ADR 003 §3.d.1).
  definition annual_cap equals
    if university_participation_present then 12000.00 else 6000.00

  # Art. 7.1, párrafo primero: el porcentaje del precepto —30 por 100, o 50 por 100 en las
  # sociedades participadas por centros de investigación o universidades— sobre la cuantía
  # invertida, menos la deducción ya aplicada en ejercicios anteriores. La deducción solo vive el
  # ejercicio de la inversión «y los dos siguientes»: fuera de esa ventana de tres ejercicios no
  # queda derecho que aplicar, ni por anticipado (inversión posterior al ejercicio consultado) ni
  # por caducidad (cuarto ejercicio y siguientes). El pendiente de cada sumando se acota en cero
  # por separado: un llamador que entregue más deducción aplicada que la que corresponde deja ese
  # pendiente en cero sin restar a los demás (ADR 003 §4.1).
  definition pending_deduction_per_investment equals
    map each investment among investments to
      if investment.investment_year <= tax_year
         and tax_year <= investment.investment_year + 2
      then
        Decimal.max of 0.0,
          (((decimal of investment.invested_amount)
            * (if investment.university_or_research_center_participated then 50% else 30%))
           - (decimal of investment.deduction_applied_in_prior_years))
      else 0.0

  # Art. 7.1, párrafos primero a quinto: la suma de los pendientes del ejercicio, acotada por el
  # tope agregado y con el suelo en cero de toda deducción en cuota (ADR 003 §4.1). La
  # comparación con el tope se hace en `decimal` sobre la suma ya compuesta —no sumando a sumando—
  # y la conversión a `money` es la única del cálculo (ADR 003 §3.d.1).
  definition company_investment_deduction equals
    Money.max of ($0,
      ($1.00 * (Decimal.min of annual_cap,
        (Decimal.sum of pending_deduction_per_investment))))
```
