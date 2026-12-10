> Module Galicia_market_and_project_deductions

# Decreto Legislativo 1/2011 (Galicia) — Artículos 5.Once y 5.Veintiuno

Deducciones de la cuota íntegra autonómica gallega por la suscripción de acciones del segmento de
empresas en expansión del mercado alternativo bolsista —con un tope y un reparto en cuatro
ejercicios— y por la suscripción de acciones o participaciones de entidades que realicen proyectos
declarados de especial interés público, social o económico —con una base máxima por entidad—.

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`).

Decisiones de modelado que la letra de los dos epígrafes no cierra y que se aplican aquí:

1. **El límite de 4.000 euros acota la deducción total, no la base ni cada ejercicio.** El
   art. 5.Once.1 concede «con un límite de 4.000 euros» la deducción del 15 % y el párrafo segundo
   reparte después «la deducción total calculada conforme al párrafo anterior», de modo que el tope
   recae sobre el importe que se prorratea. El Manual práctico de Renta 2025 de la AEAT, en su
   apartado de deducciones autonómicas de Galicia titulado «Por inversión en acciones de entidades
   que cotizan en el segmento de empresas en expansión del mercado alternativo bolsista», lo dice
   con la misma estructura: el límite máximo de la deducción es de 4.000 euros y la deducción total
   así calculada se prorratea en el ejercicio de la inversión y en los tres siguientes. El módulo
   acota a 4.000 euros el 15 % de la base y devuelve la cuarta parte, es decir, como máximo 1.000
   euros por ejercicio; leer el tope como un máximo anual multiplicaría por cuatro la deducción
   legal.
2. **Redondeo único y dónde cae (AGENTS.md §5.4 y ADR 003 §3.d.1).** La «deducción total» del
   párrafo segundo no es un importe que el texto fije en euros: el BOE la define por remisión
   («calculada conforme al párrafo anterior») y el Manual práctico de Renta 2025 de la AEAT, en el
   apartado citado en la nota 1, solo añade que «el límite máximo de la deducción es de 4.000 euros»
   y que «la deducción total así calculada se prorrateará por partes iguales en el ejercicio en el que
   se realice la inversión y en los tres ejercicios siguientes»: ni el precepto ni el Manual la
   expresan con dos decimales ni la recogen en casilla alguna. El importe legal que el contribuyente
   aplica a la cuota es la parte de cada ejercicio, compuesta por dos operaciones —el producto del
   15 % y el prorrateo en cuatro—, de modo que se arrastra entera en `decimal` y se convierte a
   `money` una sola vez, en el último paso, con el tope de 4.000 euros aplicado sobre esa misma
   cadena exacta (`Decimal.min`, sin `if`: ADR 003 §3.b). Redondear antes la deducción total a
   céntimos encadenaría dos redondeos sobre una magnitud que el texto describe como única (§3.c.3) y
   se apartaría de la AEAT, que arrastra la cadena exacta y redondea al céntimo una sola vez al final
   (§3.d.1, contrastes c02, c10 y c13 del Manual). El ADR 003 §3.c.2 ampara el `money` intermedio
   cuando el importe intermedio es un importe que la ley fija —una cuota de escala, un límite legal,
   una base que nombra—, no el producto derivado que la ley solo divide; el tope de 4.000 euros sí es
   un importe legal, pero compararlo en `decimal` no lo altera porque no tiene fracción de céntimo.
   El caso que separa las dos lecturas es una base de `$0.90`: 0,15 × 0,90 = 0,135 y
   0,135 ÷ 4 = 0,03375, que da `$0.03`; redondear antes la deducción total daría 0,14 y su cuarta
   parte 0,035, es decir `$0.04`.
3. **El divisor 4 es literal del texto.** «En el ejercicio en que se realice la inversión y en los
   tres ejercicios siguientes» son cuatro ejercicios, y el `scope` devuelve la parte de uno de
   ellos: el llamador lo invoca en cada uno de los cuatro y obtiene el mismo importe, porque la
   inversión se conoce en el ejercicio en que se realiza. El reparto no se recalcula en los
   ejercicios siguientes (no hay historial en el módulo).
4. **Requisitos y pérdida del beneficio fiscal.** El art. 5.Once.2, letras a) a d), y su párrafo
   final —los requisitos de las letras a) y c) durante todo el plazo de mantenimiento de la letra
   b)— entran como `requirements_met`: la participación máxima del 10 %, el mantenimiento de tres
   años, el domicilio social y fiscal en Galicia con la actividad no patrimonial y la escritura
   pública son hechos que el llamador acredita y resume. El apartado 3 —«El incumplimiento de los
   requisitos anteriores comporta la pérdida del beneficio fiscal»— se modela como `exception` de la
   regla del apartado 1 bajo `not requirements_met`: la negación recae sobre un agregado de
   requisitos de la propia letra y no sobre la condición de otra regla, que es el uso que
   `AGENTS.md` §1.2 permite y que `State_deductions` ya emplea. El incumplimiento sobrevenido
   obliga además, según el Manual de ayuda de Renta 2025 de la AEAT (apartado 10.11.11), a incluir en
   la declaración del ejercicio en que se produjo el incumplimiento la parte del impuesto que se dejó
   de pagar junto con los intereses de mora; esa regularización es del llamador y queda fuera del
   `scope`.
5. **Las incompatibilidades las resuelve el llamador (ADR 004 §2).** El art. 5.Once.4 y el último
   párrafo del art. 5.Veintiuno declaran incompatibles sus deducciones con otras del mismo artículo
   «para las mismas inversiones», y la elección entre ellas es del contribuyente. Por eso cada
   `scope` calcula la suya y el llamador aporta `$0` en la base de las que no practique: no hay
   `label` ni `exception` porque el texto no impone prelación alguna, sino que deja elegir.
6. **La base máxima de 10.000 euros del art. 5.Veintiuno es por entidad y acumulable entre
   ejercicios.** El precepto aplica el 20 % «sobre una base máxima de 10.000 euros para cada
   entidad, con independencia de que la inversión se realice en uno o en varios periodos
   impositivos»: el tope acota la base y no la deducción, de modo que la deducción máxima es de
   2.000 euros por entidad y ejercicio. El consumo plurianual de esa base —que las inversiones de
   varios ejercicios en la misma entidad no excedan en conjunto de 10.000 euros— exige un historial
   que el módulo no tiene y lo controla el llamador (ADR 003 §4.2).
7. **Requisitos del art. 5.Veintiuno.** La deducción se concede solo por la adquisición de acciones
   o participaciones «a consecuencia de acuerdos de constitución de sociedades o de ampliación de
   capital» de entidades «que tengan por objeto social exclusivo la realización de proyectos que
   sean declarados de especial interés público, social o económico», con la remisión a los arts. 17
   y 20 de la Ley 2/2024, de 7 de noviembre. Esos hechos entran como `requirements_met` y, si no se
   cumplen, la deducción es `$0`: sin el proyecto declarado y sin el objeto social exclusivo no hay
   beneficio que aplicar.
8. **Qué es frontera y qué no.** El 15 % y el 20 % son coeficientes que el texto fija, no umbrales
   de comparación, y se prueban por el importe que producen. Sí son fronteras los 4.000 euros —tope
   de la deducción total del art. 5.Once.1, que en la base se alcanza en 26.666,67 euros— y los
   10.000 euros de base del art. 5.Veintiuno, y ambas llevan las pruebas de `u - 0,01`, `u` y
   `u + 0,01`. El 10 % de participación del art. 5.Once.2.a) y los tres años del art. 5.Once.2.b)
   son requisitos que el llamador resume en `requirements_met` (nota 4), de modo que el módulo no
   los compara y no pueden llevar pruebas de frontera propias; los cuatro ejercicios del párrafo
   segundo del art. 5.Once.1 se fijan con el divisor literal del reparto (nota 3).
9. **Ninguna de las dos deducciones es negativa (ADR 003 §4.1).** Una cantidad invertida negativa
   está fuera de dominio y el texto no la regula, pero la regla de deducciones de la Oleada 2 es
   explícita: «toda deducción en cuota (estatal o autonómica) es una minoración y su importe nunca es
   negativo», de modo que si la entrada fuera de dominio diera un resultado negativo la salida se
   acota en `$0`. Se acota la salida de cada `scope` con `Money.max of $0, (…)`, sin condición
   negativa en el `label` y sin tocar la `exception` del apartado 3 del art. 5.Once ni la de los
   requisitos del art. 5.Veintiuno: la acotación no es un supuesto legal nuevo, sino el suelo del
   importe, y no abre ni cierra ningún conflicto de reglas.

## Artículo 5.Once. Deducción por inversión en acciones de entidades que cotizan en el segmento de empresas en expansión del mercado alternativo bolsista.

Once. Deducción por inversión en acciones de entidades que cotizan en el segmento de empresas en expansión del mercado alternativo bolsista.

1\. Los contribuyentes podrán deducir en la cuota íntegra autonómica, y con un límite de 4.000 euros, el 15 % de las cantidades invertidas durante el ejercicio en la adquisición de acciones como consecuencia de acuerdos de ampliación de capital suscritos por medio del segmento de empresas en expansión del mercado alternativo bolsista, aprobado por acuerdo del Consejo de Ministros de 30 de diciembre de 2005.

La deducción total calculada conforme al párrafo anterior se prorrateará por partes iguales en el ejercicio en que se realice la inversión y en los tres ejercicios siguientes.

2\. Para poder aplicar la deducción a que se refiere el apartado 1 han de cumplirse los requisitos siguientes:

a) La participación conseguida por el contribuyente en la sociedad objeto de la inversión no puede ser superior al 10 % de su capital social.

b) Las acciones adquiridas deben mantenerse en el patrimonio del contribuyente durante un periodo de tres años, como mínimo.

c) La sociedad objeto de la inversión debe tener el domicilio social y fiscal en Galicia, y no debe tener como actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo dispuesto por el artículo 4.8.º Dous.a) de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio.

Los requisitos indicados en las letras a) y c) anteriores deberán cumplirse durante todo el plazo de mantenimiento indicado en la letra b), contado desde la fecha de adquisición de la participación.

d) Las operaciones en que sea de aplicación la deducción deben formalizarse en escritura pública, en la cual ha de especificarse la identidad de los inversores y el importe de la inversión respectiva.

3\. El incumplimiento de los requisitos anteriores comporta la pérdida del beneficio fiscal.

4\. La deducción contenida en este apartado resultará incompatible, para las mismas inversiones, con las deducciones previstas en los apartados 9 y 10 anteriores.

## El `scope` del ticket

```catala-metadata
declaration scope GaliciaExpansionMarketInvestmentDeduction:
  # Art. 5.Once.1: «con un límite de 4.000 euros, el 15 % de las cantidades invertidas
  # durante el ejercicio en la adquisición de acciones [...] del mercado alternativo
  # bolsista».
  input investment_deduction_base content money
  # Art. 5.Once.2: requisitos de las letras a) a d) (participación máxima del 10 %,
  # mantenimiento de tres años, domicilio en Galicia y escritura pública).
  input requirements_met content boolean
  internal coefficient content decimal
  # Art. 5.Once.1, párrafo segundo: la «deducción total» es el antecedente del reparto y no un
  # importe que el texto fije en euros, así que se arrastra en `decimal` y no se redondea antes de
  # dividir (nota 2).
  internal total_deduction content decimal
  # Art. 5.Once.1, párrafo segundo: la deducción total «se prorrateará por partes iguales
  # en el ejercicio en que se realice la inversión y en los tres ejercicios siguientes».
  internal instalment_share content decimal
  output expansion_market_investment_deduction content money

declaration scope GaliciaSpecialInterestProjectInvestmentDeduction:
  # Art. 5.Veintiuno: «el 20 % de las cantidades invertidas [...] sobre una base máxima de
  # 10.000 euros para cada entidad».
  input investment_deduction_base content money
  # Art. 5.Veintiuno: proyecto declarado de especial interés público, social o económico
  # (arts. 17 y 20 de la Ley 2/2024) y objeto social exclusivo de la entidad.
  input requirements_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output special_interest_project_investment_deduction content money
```

El apartado 1 fija el tipo y el tope de la deducción total; el párrafo segundo la reparte en
cuatro ejercicios y el apartado 3 retira el beneficio si no se cumplen los requisitos del
apartado 2. Las tres reglas se encadenan con `label` y `exception` en el orden del texto.

```catala
scope GaliciaExpansionMarketInvestmentDeduction:
  # Art. 5.Once.1: «el 15 % de las cantidades invertidas durante el ejercicio en la
  # adquisición de acciones».
  definition coefficient equals 15%

  # Art. 5.Once.1: «con un límite de 4.000 euros» sobre la deducción y no sobre la base
  # (nota 1). El tope es un importe legal y entra con `Decimal.min` sobre la misma cadena
  # exacta, igual que en `Galicia_assistance_and_internet_deductions`: 4.000,00 no tiene
  # fracción de céntimo, así que la comparación no pierde precisión y no hace falta un
  # redondeo previo del producto (nota 2 y ADR 003 §3.b, §3.c.3 y §3.d.1).
  definition total_deduction equals
    Decimal.min of (decimal of investment_deduction_base * coefficient, 4000.0)

  # Art. 5.Once.1, párrafo segundo: «en el ejercicio en que se realice la inversión y en
  # los tres ejercicios siguientes» son cuatro ejercicios, y el divisor 4 es literal del
  # texto (nota 3). Es una fracción en `decimal` y no una división sobre `money` (nota 2).
  definition instalment_share equals 1.0 / 4.0

  # La cuota del ejercicio es un solo producto en `decimal` con una única conversión a
  # importe, `$1.00 * …` (AGENTS.md §5.4 y ADR 003 §3.d.1), y nunca negativa: una deducción
  # en cuota es una minoración y su importe no puede serlo (nota 9 y ADR 003 §4.1).
  label instalment_rule_art_5_once_uno
  definition expansion_market_investment_deduction equals
    Money.max of $0, ($1.00 * (total_deduction * instalment_share))

  # Art. 5.Once.3: «El incumplimiento de los requisitos anteriores comporta la pérdida del
  # beneficio fiscal» (nota 4). La negación recae sobre el agregado de requisitos del
  # apartado 2 que aporta el llamador, no sobre la condición de otra regla
  # (AGENTS.md §1.2).
  label requirements_rule_art_5_once_tres
  exception instalment_rule_art_5_once_uno
  definition expansion_market_investment_deduction
  under condition not requirements_met
  consequence equals $0
```

## Artículo 5.Veintiuno. Deducción por inversión en la adquisición de acciones o participaciones sociales en entidades que realicen determinados proyectos declarados de especial interés público, social o económico.

Veintiuno. Deducción por inversión en la adquisición de acciones o participaciones sociales en entidades que realicen determinados proyectos declarados de especial interés público, social o económico.

Los contribuyentes podrán deducir en la cuota íntegra autonómica el 20 % de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales, a consecuencia de acuerdos de constitución de sociedades o de ampliación de capital, de aquellas entidades que tengan por objeto social exclusivo la realización de proyectos que sean declarados de especial interés público, social o económico, a los que se refieren los artículos 17 y 20 de la Ley 2/2024, de 7 de noviembre, de promoción de los beneficios sociales y económicos de los proyectos que utilizan los recursos naturales de Galicia. El porcentaje de deducción prevista en este epígrafe se aplicará sobre una base máxima de 10.000 euros para cada entidad, con independencia de que la inversión se realice en uno o en varios periodos impositivos.

Esta deducción es incompatible con cualquier otra prevista en este artículo y que resulte de aplicación por la misma inversión en capital.

Un solo apartado con dos reglas: la base máxima por entidad acota la base sobre la que se aplica
el 20 % y los requisitos subjetivos del epígrafe deciden si hay deducción.

```catala
scope GaliciaSpecialInterestProjectInvestmentDeduction:
  # Art. 5.Veintiuno: «sobre una base máxima de 10.000 euros para cada entidad, con
  # independencia de que la inversión se realice en uno o en varios periodos impositivos»
  # (nota 6). El tope acota la base y no la deducción: el máximo son 2.000 euros.
  definition maximum_deduction_base equals $10,000

  # Art. 5.Veintiuno: «el 20 % de las cantidades invertidas durante el ejercicio en la
  # adquisición de acciones o participaciones sociales».
  definition coefficient equals 20%

  # Art. 5.Veintiuno: «El porcentaje de deducción prevista en este epígrafe se aplicará
  # sobre una base máxima de 10.000 euros». La base acotada se multiplica una sola vez, de
  # modo que el producto sobre `money` redondea un único céntimo y no hay cadena que
  # arrastrar en `decimal` (ADR 003 §3.d.1). La salida no puede ser negativa: una deducción
  # en cuota es una minoración (nota 9 y ADR 003 §4.1).
  label project_deduction_rule_art_5_veintiuno
  definition special_interest_project_investment_deduction equals
    Money.max of $0,
      ((Money.min of investment_deduction_base, maximum_deduction_base) * coefficient)

  # Art. 5.Veintiuno: la deducción alcanza solo a las entidades «que tengan por objeto
  # social exclusivo la realización de proyectos que sean declarados de especial interés
  # público, social o económico» y a las inversiones nacidas de acuerdos de constitución o
  # ampliación de capital (nota 7). Sin esos hechos no hay deducción que aplicar.
  label requirements_rule_art_5_veintiuno
  exception project_deduction_rule_art_5_veintiuno
  definition special_interest_project_investment_deduction
  under condition not requirements_met
  consequence equals $0
```
