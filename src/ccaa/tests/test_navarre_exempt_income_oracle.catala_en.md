> Using Navarre_exempt_income

# Tests (Oracle) — W2-NA-02 Rentas exentas del IRPF foral de Navarra: supuestos con límite y total exento (art. 7)

Casos del **Oracle ciego**. Cada valor esperado de este fichero está deducido a mano del texto legal
fijado, con la aritmética escrita junto al caso, y **no** procede de ninguna ejecución del módulo ni de
sus tests (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni su fichero de tests: si un caso
falla, el hallazgo es que la implementación (o la `catala-metadata` congelada) no reproduce el BOE, y se
escala con el cierre JSON del ticket sin ajustar el caso.

Texto fijado: `sources/ccaa/2026/navarra/BON-n-2008-90013.md` (BON-n-2008-90013, commit
`5e54720246ed751d514d34ea7335c2b88a78725c`), artículo 7, líneas 271-467. La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/navarra.json`, con huella
`bada3856618d10d2a71efba66d6b0e157886d675597c81d89496ce025f67cc4b`.

## 1. Texto fijado (cita literal de `sources/`)

###### Artículo 7. Rentas exentas.

Estarán exentas las siguientes rentas:

**Letra c) — indemnizaciones por despido o cese (líneas 291-297)**

c) Las indemnizaciones por despido o cese del trabajador en la cuantía establecida con carácter obligatorio en el Estatuto de los Trabajadores, en su normativa de desarrollo o, en su caso, en la normativa reguladora de la ejecución de sentencias, sin que pueda considerarse como tal la establecida en virtud de convenio, pacto o contrato.

Sin perjuicio de lo dispuesto en el párrafo anterior, en los supuestos de despidos colectivos realizados de conformidad con lo establecido en el artículo 51 del Estatuto de los Trabajadores o producidos por las causas previstas en el artículo 52.c.) del citado Estatuto siempre que en ambos casos se deban a causas económicas, técnicas, organizativas, de producción o por fuerza mayor, quedará exenta la parte de indemnización percibida que no supere los límites establecidos con carácter obligatorio en el mencionado Estatuto para el despido improcedente.

El importe de la indemnización exenta a que se refiere esta letra tendrá como límite máximo la cantidad de 180.000 euros.

**Letra n) — trabajos realizados en el extranjero (líneas 353-361)**

n) Los rendimientos del trabajo percibidos por trabajos efectivamente realizados en el extranjero, con los siguientes requisitos:

3.º Que en el territorio en que se realicen los trabajos se aplique un impuesto de naturaleza idéntica o análoga a la de este Impuesto y no se trate de un país o territorio considerado como paraíso fiscal. Se considerará cumplido este requisito cuando el país o territorio en el que se realicen los trabajos tenga suscrito con España un convenio para evitar la doble imposición internacional que contenga cláusula de intercambio de información.

La exención se aplicará a las retribuciones devengadas durante los días de estancia en el extranjero, con el límite máximo de 60.000 euros anuales. Reglamentariamente podrá establecerse el procedimiento para calcular el importe diario exento.

**Letra w) — premio por la invención de activos intangibles (líneas 393-401)**

w) Los rendimientos del trabajo de carácter extraordinario o suplementario que se satisfagan a las personas trabajadoras de la empresa como premio por la invención de activos intangibles que estén incluidos en el primer párrafo del artículo 39.1 de la Ley Foral 26/2016, del Impuesto sobre Sociedades, siempre que se cumplan las siguientes condiciones:

El límite máximo será de 30.000 euros por cada una de las invenciones realizadas, con independencia de los periodos impositivos en los que se perciban las rentas.

**Letra x) — rendimientos destinados a adquirir participaciones de la empresa (línea 403)**

x) Los rendimientos del trabajo de carácter extraordinario o suplementario, satisfechos por las sociedades a sus trabajadores, destinados a la adquisición o suscripción de participaciones en el capital social de la empresa en la que presten sus servicios o de las de cualquiera de las sociedades integrantes del grupo en el sentido del artículo 42 del Código de Comercio, con un límite de 20.000 euros anuales, siempre que:

**Letra z) — ayudas agrarias y de transporte (líneas 417-427)**

z)

1º Las ayudas financiadas totalmente por el Fondo Europeo Agrícola de Garantía (FEAGA), percibidas por quienes en la fecha de devengo del impuesto tengan la consideración de agricultor a título principal o sean titulares de explotaciones agrarias prioritarias, conforme a lo previsto en el texto refundido de la Ley Foral del Registro de Explotaciones Agrarias de Navarra aprobado por Decreto Foral Legislativo 150/2002, de 2 de julio, así como las ayudas del programa de desarrollo rural de Navarra cofinanciadas por el Fondo Europeo Agrícola de Desarrollo Rural (FEADER).

El importe máximo y conjunto de la exención correspondiente a las ayudas citadas en el párrafo anterior no podrá superar 20.000 euros.

También estarán exentas, sin sujeción al límite y requisitos establecidos en los párrafos anteriores, las ayudas de la política agraria comunitaria a los regímenes en favor del clima y del medio ambiente (eco-regímenes) y las ayudas públicas para la primera instalación de agricultores.

2.º Las ayudas para la transformación de flotas de transporte de viajeros y de mercancías de empresas privadas prestadoras de servicios de transporte por carretera concedidas al amparo del Real Decreto 983/2021, de 16 de noviembre; así como las ayudas para la modernización de empresas de transporte de viajeros y de empresas que intervienen en el transporte de mercancías por carretera, concedidas al amparo del Real Decreto 902/2022, de 25 de octubre.

El importe máximo y conjunto de la exención correspondiente a las ayudas citadas en el párrafo anterior no podrá superar 20.000 euros.

## 2. Cómo se deduce cada valor esperado

| `scope` | Entrada | Artículo | Regla del texto | Operador (ADR 003 §1.1) |
| :--- | :--- | :--- | :--- | :--- |
| `NavarreCappedExemptions` | `dismissal_indemnity`, `legally_mandatory_dismissal_indemnity` | 7.c) | exenta la indemnización «en la cuantía establecida con carácter obligatorio», con «límite máximo» de 180.000 euros | `min` de las tres magnitudes y suelo en `$0` |
| `NavarreCappedExemptions` | `foreign_work_income` | 7.n) | «con el límite máximo de 60.000 euros anuales» | `min`, suelo `$0` |
| `NavarreCappedExemptions` | `invention_reward_income` | 7.w) | «El límite máximo será de 30.000 euros por cada una de las invenciones» | `min`, suelo `$0` |
| `NavarreCappedExemptions` | `share_purchase_income` | 7.x) | «con un límite de 20.000 euros anuales» | `min`, suelo `$0` |
| `NavarreCappedExemptions` | `feaga_feader_aid`, `fleet_conversion_aid` | 7.z) | «importe máximo y conjunto … no podrá superar 20.000 euros», un límite por cada párrafo | `min` por párrafo y suma de los dos, suelo `$0` |
| `NavarreExemptIncome` | `uncapped_exempt_income`, `capped_exempt_income` | 7.a)-7.z) | total exento = rentas exentas sin límite + rentas exentas con límite | suma, suelo `$0` en cada sumando (ADR 003 §4.1) |

Precisiones que fijan los valores esperados:

- **El límite del art. 7.c) se mide sobre la indemnización exenta, no sobre la satisfecha.** El texto
  exime la indemnización «en la cuantía establecida con carácter obligatorio en el Estatuto de los
  Trabajadores» y añade que «el importe de la indemnización exenta … tendrá como límite máximo la
  cantidad de 180.000 euros». Las tres cotas se encadenan: lo exento no puede superar lo percibido
  (nadie puede dejar exento lo que no cobró), ni la cuantía obligatoria, ni 180.000 euros. La parte
  obligatoria la aporta el llamador en `legally_mandatory_dismissal_indemnity`.
- **Suelo `$0` en cada salida y en cada sumando** (ADR 003 §4.1, regla de las deducciones de la Oleada
  2 por analogía: un importe exento negativo no tiene encaje legal). Es la evidencia de la clase de
  entrada `negative_money` del ticket.
- **Dos topes de 20.000 euros en el art. 7.z).** La frase «El importe máximo y conjunto de la exención
  correspondiente a las ayudas citadas en el párrafo anterior no podrá superar 20.000 euros» aparece
  dos veces: una tras el párrafo de las ayudas FEAGA/FEADER (z).1.º) y otra tras el de la transformación
  de flotas (z).2.º). «Conjunto» agrupa las ayudas **de su párrafo**, no las de los dos: los topes son
  independientes y el máximo exento de las dos letras sumadas es 40.000 euros. Queda como duda en el
  cierre por si el Planner quería un único tope (véase `W2-NA-02__oracle.json`).
- **`NavarreExemptIncome` no vuelve a aplicar los topes**: su `exempt_income_total` es la suma de las
  rentas ya exentas. El máximo que puede llegar por el segundo sumando es 180.000 + 60.000 + 30.000 +
  20.000 + 20.000 + 20.000 = 330.000 euros.

## 3. Casos del art. 7.c) — indemnización por despido o cese (`$180,000.00`)

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Zero:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Zero:
  # Punto 0 de las cinco magnitudes del bloque: sin renta no hay exención.
  # -- dismissal_indemnity: $0.00 (art. 7.c)
  # -- legally_mandatory_dismissal_indemnity: $0.00 (art. 7.c, cuantía obligatoria del ET)
  # -- foreign_work_income: $0.00 (art. 7.n)
  # -- invention_reward_income: $0.00 (art. 7.w)
  # -- share_purchase_income: $0.00 (art. 7.x)
  # -- feaga_feader_aid: $0.00 (art. 7.z.1.º)
  # -- fleet_conversion_aid: $0.00 (art. 7.z.2.º)
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_One_Cent:
  # Punto 0,01 del bloque: min(0,01 ; 50.000,00 ; 180.000,00) = 0,01.
  # -- dismissal_indemnity: $0.01 (percibido)
  # -- legally_mandatory_dismissal_indemnity: $50,000.00 (cuantía obligatoria del ET)
  definition result.dismissal_indemnity equals $0.01
  definition result.legally_mandatory_dismissal_indemnity equals $50,000.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Below_Cap_By_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Below_Cap_By_One_Cent:
  # u - 0,01 del umbral de 180.000,00: min(179.999,99 ; 250.000,00) = 179.999,99, que no
  # llega al límite del art. 7.c), así que se exime entero.
  definition result.dismissal_indemnity equals $179,999.99
  definition result.legally_mandatory_dismissal_indemnity equals $250,000.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $179,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_At_Cap:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_At_Cap:
  # u del umbral: min(180.000,00 ; 250.000,00) = 180.000,00, exactamente el límite máximo
  # del art. 7.c). «no podrá superar» deja el valor exacto dentro (ADR 003 §1.1).
  definition result.dismissal_indemnity equals $180,000.00
  definition result.legally_mandatory_dismissal_indemnity equals $250,000.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $180,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Above_Cap_By_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Above_Cap_By_One_Cent:
  # u + 0,01: min(180.000,01 ; 250.000,00) = 180.000,01 > 180.000,00, luego el exceso de
  # 0,01 euros tributa y la salida se queda en el tope: 180.000,00.
  definition result.dismissal_indemnity equals $180,000.01
  definition result.legally_mandatory_dismissal_indemnity equals $250,000.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $180,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Well_Above_Cap:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Well_Above_Cap:
  # Indemnización de 300.000,00 íntegramente obligatoria: min(300.000,00 ; 300.000,00) =
  # 300.000,00 y el tope del art. 7.c) deja exentos 180.000,00; tributan 120.000,00.
  definition result.dismissal_indemnity equals $300,000.00
  definition result.legally_mandatory_dismissal_indemnity equals $300,000.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $180,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Excess_From_Agreement:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Excess_From_Agreement:
  # Cobrado 100.000,00 y obligatorio 80.000,00: los 20.000,00 de exceso «en virtud de
  # convenio, pacto o contrato» no son exentos (art. 7.c párrafo primero, último inciso).
  definition result.dismissal_indemnity equals $100,000.00
  definition result.legally_mandatory_dismissal_indemnity equals $80,000.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $80,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Paid_Below_Mandatory:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Paid_Below_Mandatory:
  # Cobrado 50.000,00 con una cuantía obligatoria de 60.000,00: la exención no puede
  # alcanzar a lo no percibido, luego min(50.000,00 ; 60.000,00) = 50.000,00.
  definition result.dismissal_indemnity equals $50,000.00
  definition result.legally_mandatory_dismissal_indemnity equals $60,000.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $50,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Negative:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Dismissal_Negative:
  # Clase de entrada negative_money: una indemnización negativa es un dato fuera de dominio
  # y la exención se acota en $0 (no puede minorar la renta del trabajo).
  definition result.dismissal_indemnity equals -$1,000.00
  definition result.legally_mandatory_dismissal_indemnity equals -$1,000.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $0.00
```

## 4. Casos del art. 7.n) — trabajos realizados en el extranjero (`$60,000.00`)

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Foreign_Below_Cap_By_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Foreign_Below_Cap_By_One_Cent:
  # u - 0,01 del umbral de 60.000,00 anuales: 59.999,99 < 60.000,00, se exime entero.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $59,999.99
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_foreign_work_income = $59,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Foreign_At_Cap:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Foreign_At_Cap:
  # u del umbral: 60.000,00 es exactamente «el límite máximo de 60.000 euros anuales».
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $60,000.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_foreign_work_income = $60,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Foreign_Above_Cap_By_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Foreign_Above_Cap_By_One_Cent:
  # u + 0,01: 60.000,01 > 60.000,00, el céntimo de exceso tributa como rendimiento del
  # trabajo y la salida se queda en 60.000,00.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $60,000.01
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_foreign_work_income = $60,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Foreign_Well_Above_Cap:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Foreign_Well_Above_Cap:
  # 120.000,00 devengados: exentos 60.000,00 y tributan 60.000,00.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $120,000.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_foreign_work_income = $60,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Foreign_Negative:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Foreign_Negative:
  # Clase de entrada negative_money: rendimiento negativo → exención acotada en $0.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals -$500.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_foreign_work_income = $0.00
```

## 5. Casos del art. 7.w) — premio por la invención (`$30,000.00`)

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Invention_Below_Cap_By_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Invention_Below_Cap_By_One_Cent:
  # u - 0,01 del umbral de 30.000,00 por invención: 29.999,99 < 30.000,00, se exime entero.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $29,999.99
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_invention_reward_income = $29,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Invention_At_Cap:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Invention_At_Cap:
  # u del umbral: 30.000,00 es el «límite máximo … por cada una de las invenciones».
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $30,000.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_invention_reward_income = $30,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Invention_Above_Cap_By_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Invention_Above_Cap_By_One_Cent:
  # u + 0,01: 30.000,01 supera el tope de la letra w), así que la salida se queda en
  # 30.000,00 y 0,01 tributa como rendimiento del trabajo.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $30,000.01
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_invention_reward_income = $30,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Invention_Negative:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Invention_Negative:
  # Clase de entrada negative_money en la magnitud más pequeña posible: -0,01 → $0.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals -$0.01
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_invention_reward_income = $0.00
```

## 6. Casos del art. 7.x) — rendimientos para adquirir participaciones (`$20,000.00`)

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Shares_Below_Cap_By_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Shares_Below_Cap_By_One_Cent:
  # u - 0,01 del umbral de 20.000,00 anuales: 19.999,99 < 20.000,00, se exime entero.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $19,999.99
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_share_purchase_income = $19,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Shares_At_Cap:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Shares_At_Cap:
  # u del umbral: 20.000,00 es el «límite de 20.000 euros anuales» de la letra x).
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $20,000.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_share_purchase_income = $20,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Shares_Above_Cap_By_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Shares_Above_Cap_By_One_Cent:
  # u + 0,01: 20.000,01 excede el límite y la salida se queda en 20.000,00.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $20,000.01
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_share_purchase_income = $20,000.00
```

## 7. Casos del art. 7.z) — ayudas agrarias y de flotas (`$20,000.00` por párrafo)

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Agricultural_Below_Cap_By_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Agricultural_Below_Cap_By_One_Cent:
  # u - 0,01 del tope de 20.000,00 del párrafo z).1.º: 19.999,99 de ayudas FEAGA/FEADER,
  # sin ayudas de flotas → 19.999,99 + 0,00 = 19.999,99.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $19,999.99
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_agricultural_aids = $19,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Agricultural_At_Cap:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Agricultural_At_Cap:
  # u del tope: 20.000,00 + 0,00 = 20.000,00, exactamente el «importe máximo y conjunto»
  # del párrafo z).1.º, que es un máximo y deja el valor exacto exento.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $20,000.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_agricultural_aids = $20,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Agricultural_Above_Cap_By_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Agricultural_Above_Cap_By_One_Cent:
  # u + 0,01: 20.000,01 de ayudas FEAGA/FEADER, el párrafo z).1.º sólo exime 20.000,00
  # y 0,01 queda sujeto.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $20,000.01
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_agricultural_aids = $20,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Fleet_Above_Cap_By_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Fleet_Above_Cap_By_One_Cent:
  # El párrafo z).2.º tiene su propio tope de 20.000,00 «conjunto» para las ayudas de
  # flotas: 0,00 + min(20.000,01 ; 20.000,00) = 0,00 + 20.000,00 = 20.000,00.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $20,000.01
  assertion result.exempt_agricultural_aids = $20,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Agricultural_And_Fleet_Two_Caps:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Agricultural_And_Fleet_Two_Caps:
  # Los dos topes de 20.000,00 son independientes porque cada uno acota «las ayudas citadas
  # en el párrafo anterior», esto es, las de su propio ordinal:
  #   min(32.000,00 ; 20.000,00) = 20.000,00  (z).1.º, FEAGA/FEADER)
  #   min(32.000,00 ; 20.000,00) = 20.000,00  (z).2.º, flotas)
  #   20.000,00 + 20.000,00 = 40.000,00 exentos de las dos letras.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $32,000.00
  definition result.fleet_conversion_aid equals $32,000.00
  assertion result.exempt_agricultural_aids = $40,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Capped_Exemptions_Agricultural_Negative:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_Oracle_Navarre_Capped_Exemptions_Agricultural_Negative:
  # Clase de entrada negative_money en las dos ayudas del art. 7.z): -1,00 + -1,00 acotado
  # sumando a sumando es 0,00 + 0,00 = 0,00.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals -$1.00
  definition result.fleet_conversion_aid equals -$1.00
  assertion result.exempt_agricultural_aids = $0.00
```

## 8. Casos del total exento (`NavarreExemptIncome`)

```catala
#[test]
declaration scope Test_Oracle_Navarre_Exempt_Income_Total_Zero:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope Test_Oracle_Navarre_Exempt_Income_Total_Zero:
  # Punto 0: 0,00 + 0,00 = 0,00.
  definition result.uncapped_exempt_income equals $0.00
  definition result.capped_exempt_income equals $0.00
  assertion result.exempt_income_total = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Exempt_Income_Total_One_Cent_Uncapped:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope Test_Oracle_Navarre_Exempt_Income_Total_One_Cent_Uncapped:
  # Punto 0,01 en el sumando sin límite: 0,01 + 0,00 = 0,01.
  definition result.uncapped_exempt_income equals $0.01
  definition result.capped_exempt_income equals $0.00
  assertion result.exempt_income_total = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Exempt_Income_Total_One_Cent_Capped:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope Test_Oracle_Navarre_Exempt_Income_Total_One_Cent_Capped:
  # Punto 0,01 en el sumando con límite: 0,00 + 0,01 = 0,01.
  definition result.uncapped_exempt_income equals $0.00
  definition result.capped_exempt_income equals $0.01
  assertion result.exempt_income_total = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Exempt_Income_Total_Typical:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope Test_Oracle_Navarre_Exempt_Income_Total_Typical:
  # Caso ordinario: 10.000,00 de rentas exentas sin límite (p. ej. anualidades por
  # alimentos del art. 7.i) más 5.000,00 ya acotadas: 10.000,00 + 5.000,00 = 15.000,00.
  definition result.uncapped_exempt_income equals $10,000.00
  definition result.capped_exempt_income equals $5,000.00
  assertion result.exempt_income_total = $15,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Exempt_Income_Total_Maximum_Capped:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope Test_Oracle_Navarre_Exempt_Income_Total_Maximum_Capped:
  # Tope máximo que puede llegar del bloque con límite: 180.000,00 (7.c) + 60.000,00
  # (7.n) + 30.000,00 (7.w) + 20.000,00 (7.x) + 20.000,00 (7.z.1.º) + 20.000,00 (7.z.2.º)
  # = 330.000,00. El total no vuelve a aplicar ningún tope: 0,00 + 330.000,00.
  definition result.uncapped_exempt_income equals $0.00
  definition result.capped_exempt_income equals $330,000.00
  assertion result.exempt_income_total = $330,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Exempt_Income_Total_Capped_Above_Maximum:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope Test_Oracle_Navarre_Exempt_Income_Total_Capped_Above_Maximum:
  # El segundo sumando llega ya acotado por el bloque que lo produce; el total no lo
  # recorta otra vez: 1.000,00 + 400.000,00 = 401.000,00.
  definition result.uncapped_exempt_income equals $1,000.00
  definition result.capped_exempt_income equals $400,000.00
  assertion result.exempt_income_total = $401,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Exempt_Income_Total_Negative_Uncapped:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope Test_Oracle_Navarre_Exempt_Income_Total_Negative_Uncapped:
  # Clase de entrada negative_money: el sumando negativo se acota en $0 y no minora al
  # otro (ADR 003 §4.1, suelo en cada sumando): 0,00 + 5.000,00 = 5.000,00.
  definition result.uncapped_exempt_income equals -$3,000.00
  definition result.capped_exempt_income equals $5,000.00
  assertion result.exempt_income_total = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_Exempt_Income_Total_Both_Negative:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope Test_Oracle_Navarre_Exempt_Income_Total_Both_Negative:
  # Clase de entrada negative_money en los dos sumandos: 0,00 + 0,00 = 0,00 (el total no
  # puede ser negativo). Con un solo suelo en la salida el resultado sería el mismo, pero
  # el suelo por sumando es lo que fija ADR 003 §4.1.
  definition result.uncapped_exempt_income equals -$1.00
  definition result.capped_exempt_income equals -$1.00
  assertion result.exempt_income_total = $0.00
```
