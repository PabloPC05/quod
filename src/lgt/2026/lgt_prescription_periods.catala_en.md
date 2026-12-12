> Module Lgt_prescription_periods

# W6-LGT-05 — Plazos de prescripción: los cuatro años del art. 66 y los diez años del art. 66 bis para comprobar bases y deducciones

Modela los dos plazos que este bloque de la LGT fija en cifras cerradas: los cuatro años del
art. 66, comunes a los cuatro derechos de sus letras a) a d) (`LgtPrescriptionPeriod`), y los
diez años del art. 66 bis.2 para comprobar bases o cuotas compensadas y deducciones aplicadas,
con su día inicial (`LgtCompensationCheckPeriod`). El art. 66 bis.1 —la regla de no aplicación
del art. 66 a la comprobación— y el art. 66 bis.3 —la obligación de aportar liquidaciones y
contabilidad— se transcriben y no se modelan: el primero fija el plazo general de comprobación en
el del derecho a liquidar y el segundo no es un plazo.

Texto literal copiado sin modificar de `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`
(BOE-A-2003-23186, commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), entrada `LGT_58_2003`
del `sources/MANIFEST.json`. Se omiten las notas `<small>` de consolidación como historial de
reformas, salvo las del art. 66 bis, que se citan en la sección 4 porque acotan su aplicación en
el tiempo (ADR 018 §15).

## Alcance del módulo

- `LgtPrescriptionPeriod` — art. 66: el plazo de cuatro años de los cuatro derechos, con la
  enumeración que documenta el objeto de cada cómputo.
- `LgtCompensationCheckPeriod` — arts. 66 bis.1 y 66 bis.2: el plazo del derecho a comprobar
  bases o cuotas compensadas y deducciones aplicadas (diez años) y su día inicial, junto con el
  plazo general de comprobación (cuatro años) para cualquier otra materia.

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 66 bis.1: es una regla de no aplicación del art. 66 a la comprobación; no añade una cifra
  propia y entra como el plazo general de cuatro años (ADR 018 §12, decisión 2).
- Art. 66 bis.2, párrafos segundo y tercero: el alcance de la comprobación en las inspecciones de
  alcance general del art. 148 y la exigencia de que el derecho a liquidar no esté prescrito son
  condiciones de procedimiento, no reglas de cuantificación del plazo (ADR 018 §12, decisión 3).
- Art. 66 bis.3: la aportación de liquidaciones y contabilidad es una obligación documental, no un
  plazo (ADR 018 §12, decisión 4).

## 1. Los cuatro años del art. 66

###### Artículo 66. Plazos de prescripción.

Prescribirán a los cuatro años los siguientes derechos:

a) El derecho de la Administración para determinar la deuda tributaria mediante la oportuna liquidación.

b) El derecho de la Administración para exigir el pago de las deudas tributarias liquidadas y autoliquidadas.

c) El derecho a solicitar las devoluciones derivadas de la normativa de cada tributo, las devoluciones de ingresos indebidos y el reembolso del coste de las garantías.

d) El derecho a obtener las devoluciones derivadas de la normativa de cada tributo, las devoluciones de ingresos indebidos y el reembolso del coste de las garantías.

- **Modelado.** `LgtPrescriptionPeriod` publica `prescription_years` como `integer` con la cifra
  del precepto para cada uno de los cuatro derechos, que la enumeración `LgtPrescribedRight`
  nombra uno a uno. El precepto no distingue plazos entre las letras a) a d): «Prescribirán a los
  cuatro años los siguientes derechos».
- El plazo se publica para que ningún consumidor escriba la cifra dos veces: los arts. 67 y 68
  (W6-LGT-06 y W6-LGT-07) componen el cómputo y la interrupción sobre este plazo (ADR 018 §12,
  decisión 1).

## 2. El derecho a comprobar del art. 66 bis.1

###### Artículo 66 bis. Derecho a comprobar e investigar.

1\. La prescripción de derechos establecida en el artículo 66 de esta Ley no afectará al derecho de la Administración para realizar comprobaciones e investigaciones conforme al artículo 115 de esta Ley, salvo lo dispuesto en el apartado siguiente.

- **Modelado.** El apartado no fija un plazo propio: dice que la prescripción del art. 66 «no
  afectará al derecho de la Administración para realizar comprobaciones e investigaciones», es
  decir, que el derecho a comprobar se rige por el plazo del derecho a liquidar. Por eso
  `LgtCompensationCheckPeriod` devuelve cuatro años cuando la comprobación no versa sobre bases,
  cuotas o deducciones (ADR 018 §12, decisión 2).
- «Salvo lo dispuesto en el apartado siguiente» es la excepción que modela el apartado 2: las
  bases y deducciones no siguen los cuatro años, sino los diez.

## 3. Los diez años de las bases y deducciones (art. 66 bis.2)

2\. El derecho de la Administración para iniciar el procedimiento de comprobación de las bases o cuotas compensadas o pendientes de compensación o de deducciones aplicadas o pendientes de aplicación, prescribirá a los diez años a contar desde el día siguiente a aquel en que finalice el plazo reglamentario establecido para presentar la declaración o autoliquidación correspondiente al ejercicio o periodo impositivo en que se generó el derecho a compensar dichas bases o cuotas o a aplicar dichas deducciones.

En los procedimientos de inspección de alcance general a que se refiere el artículo 148 de esta Ley, respecto de obligaciones tributarias y periodos cuyo derecho a liquidar no se encuentre prescrito, se entenderá incluida, en todo caso, la comprobación de la totalidad de las bases o cuotas pendientes de compensación o de las deducciones pendientes de aplicación, cuyo derecho a comprobar no haya prescrito de acuerdo con lo dispuesto en el párrafo anterior. En otro caso, deberá hacerse expresa mención a la inclusión, en el objeto del procedimiento, de la comprobación a que se refiere este apartado, con indicación de los ejercicios o periodos impositivos en que se generó el derecho a compensar las bases o cuotas o a aplicar las deducciones que van a ser objeto de comprobación.

La comprobación a que se refiere este apartado y, en su caso, la corrección o regularización de bases o cuotas compensadas o pendientes de compensación o deducciones aplicadas o pendientes de aplicación respecto de las que no se hubiese producido la prescripción establecida en el párrafo primero, sólo podrá realizarse en el curso de procedimientos de comprobación relativos a obligaciones tributarias y periodos cuyo derecho a liquidar no se encuentre prescrito.

- **Modelado.** `compensated_bases_or_applied_deductions_to_check` es el hecho del llamador que
  separa los dos plazos: si es cierto, la comprobación es de «las bases o cuotas compensadas o
  pendientes de compensación o de deducciones aplicadas o pendientes de aplicación» y el plazo es
  de diez años; si es falso, rige el plazo general de cuatro años del art. 66 bis.1. La relación
  entre los dos se escribe con `label`/`exception`, como la jerarquía que el precepto establece, y
  sin condiciones negativas (AGENTS.md §1.2).
- `check_right_prescription_start_date` es «el día siguiente a aquel en que finalice el plazo
  reglamentario establecido para presentar la declaración o autoliquidación correspondiente al
  ejercicio o periodo impositivo en que se generó el derecho». Se obtiene sumando un día a
  `filing_deadline_date`: la suma de un día no tiene la ambigüedad de fin de mes de los meses y
  los años, así que no hay redondeo que aplicar (ADR 018 §13).
- El día inicial es el mismo en las dos ramas del scope porque la regla del apartado 2 es
  literalmente la del art. 67.1.a) para el derecho a liquidar. El módulo no compone la
  prescripción: publica el plazo y su día inicial y deja el cómputo al cierre de la oleada
  (ADR 018 §12, decisión 3).

## 4. La aportación documental del art. 66 bis.3 (citada, no modelada)

3\. Salvo que la normativa propia de cada tributo establezca otra cosa, la limitación del derecho a comprobar a que se refiere el apartado anterior no afectará a la obligación de aportación de las liquidaciones o autoliquidaciones en que se incluyeron las bases, cuotas o deducciones y la contabilidad con ocasión de procedimientos de comprobación e investigación de ejercicios no prescritos en los que se produjeron las compensaciones o aplicaciones señaladas en dicho apartado.

- **Modelado.** El apartado 3 no fija un plazo: limita el efecto de la limitación del derecho a
  comprobar sobre la obligación de aportar las liquidaciones y la contabilidad. Se transcribe y no
  se modela (ADR 018 §12, decisión 4).
- Notas de consolidación que acompañan al artículo en el texto fijado:

<small>Se añade por el art. único.8 de la Ley 34/2015, de 21 de septiembre. [Ref. BOE-A-2015-10143#aunico](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-10143).</small>

<small>Téngase en cuenta para su aplicación la disposición transitoria única.2 de la citada Ley.</small>

- La segunda nota remite a la disposición transitoria única.2 de la Ley 34/2015 para la
  aplicación del precepto. No añade una cifra ni un plazo: se cita y no se modela (ADR 018 §15).

## 5. Contrato de las entradas

`LgtPrescriptionPeriod`

- `prescribed_right` — derecho del art. 66 cuyo plazo se consulta: la letra a)
  (`DetermineTaxDebtByAssessment`), la b) (`EnforcePaymentOfLiquidatedDebt`), la c)
  (`RequestRefunds`) o la d) (`ObtainRefunds`). Los cuatro comparten plazo.

`LgtCompensationCheckPeriod`

- `compensated_bases_or_applied_deductions_to_check` — la comprobación versa sobre bases o cuotas
  compensadas o pendientes de compensación, o sobre deducciones aplicadas o pendientes de
  aplicación (art. 66 bis.2); si es falso, la comprobación es de otra materia y rige el art. 66
  bis.1.
- `filing_deadline_date` — último día del plazo reglamentario para presentar la declaración o
  autoliquidación del ejercicio o periodo impositivo en que se generó el derecho a compensar o a
  aplicar la deducción (art. 66 bis.2). Lo fija la normativa de cada tributo y no está en
  `sources/`: lo entrega el llamador.

Salidas de `LgtCompensationCheckPeriod`

- `check_right_prescription_years` — 10 si la comprobación es la del art. 66 bis.2; 4 en otro
  caso (art. 66 bis.1).
- `check_right_prescription_start_date` — el día siguiente a `filing_deadline_date`
  (art. 66 bis.2).

## 6. Notas de modelado

- No hay importes: los dos plazos son `integer` de años y la única fecha es un día siguiente, de
  modo que el módulo no tiene redondeo ni cadena en `decimal` (ADR 003 §3.d).
- El módulo no divide por ningún campo: no hay divisor que blindar.
- Los umbrales del backlog («4 años» y «10 años») son años enteros del precepto: no son fronteras
  en dinero y no admiten los literales `u-0.01` / `u+0.01`. La frontera que sí tiene dos lados es
  la del día inicial, y los tests la prueban en fin de mes y en el 29 de febrero bisiesto.

```catala-metadata
declaration enumeration LgtPrescribedRight:
  # Art. 66: los cuatro derechos que prescriben a los cuatro años.
  -- DetermineTaxDebtByAssessment
  -- EnforcePaymentOfLiquidatedDebt
  -- RequestRefunds
  -- ObtainRefunds

declaration scope LgtPrescriptionPeriod:
  # Art. 66: cuatro años para cada uno de los cuatro derechos.
  input prescribed_right content LgtPrescribedRight
  output prescription_years content integer

declaration scope LgtCompensationCheckPeriod:
  # Arts. 66 bis.1 y 66 bis.2: la prescripción del art. 66 no afecta al derecho a comprobar, salvo
  # las bases o cuotas compensadas y las deducciones aplicadas, que prescriben a los diez años desde
  # el día siguiente al del plazo reglamentario de presentación.
  input compensated_bases_or_applied_deductions_to_check content boolean
  input filing_deadline_date content date
  output check_right_prescription_years content integer
  output check_right_prescription_start_date content date
```

```catala
scope LgtPrescriptionPeriod:
  # Art. 66: «Prescribirán a los cuatro años los siguientes derechos» y sus letras a) a d)
  # enumeran los cuatro derechos sin distinguir plazos entre ellos. La cifra se publica una
  # sola vez para que ningún consumidor la escriba dos veces (ADR 018 §12, decisión 1).
  definition prescription_years equals
    match prescribed_right with pattern
    -- DetermineTaxDebtByAssessment: 4
    -- EnforcePaymentOfLiquidatedDebt: 4
    -- RequestRefunds: 4
    -- ObtainRefunds: 4
```

```catala
scope LgtCompensationCheckPeriod:
  # Art. 66 bis.1: «La prescripción de derechos establecida en el artículo 66 de esta Ley no
  # afectará al derecho de la Administración para realizar comprobaciones e investigaciones
  # conforme al artículo 115 de esta Ley, salvo lo dispuesto en el apartado siguiente». El
  # apartado no fija una cifra propia: el plazo general de comprobación es el del derecho a
  # liquidar, los cuatro años del art. 66 (ADR 018 §12, decisión 2).
  label art_66_bis_1_plazo_general_de_comprobacion
  definition check_right_prescription_years equals 4

  # Art. 66 bis.2: el derecho a comprobar «las bases o cuotas compensadas o pendientes de
  # compensación o de deducciones aplicadas o pendientes de aplicación» «prescribirá a los diez
  # años». Es la excepción que el «salvo lo dispuesto en el apartado siguiente» del 66 bis.1
  # remite, y por eso cuelga de la definición anterior como excepción encadenada.
  label art_66_bis_2_diez_anios_bases_y_deducciones
  exception art_66_bis_1_plazo_general_de_comprobacion
  definition check_right_prescription_years
  under condition compensated_bases_or_applied_deductions_to_check
  consequence equals 10

  # Art. 66 bis.2: el plazo se cuenta «desde el día siguiente a aquel en que finalice el plazo
  # reglamentario establecido para presentar la declaración o autoliquidación». Sumar un día no
  # tiene la ambigüedad de fin de mes de los meses y los años, de modo que no hay redondeo que
  # aplicar y el día siguiente es exacto (ADR 018 §13).
  definition check_right_prescription_start_date equals
    Date.add_round_down of filing_deadline_date, 1 day
```
