> Using Ss_contribution_quota

# Tests de frontera — W4-SS-02 Tipos de cotización y cuota del Régimen General: aportación empresarial y obrera por contingencia

Cada umbral del texto legal se prueba en sus puntos de frontera. El umbral en dinero es `$0` y se
prueba en `$0` y en `$0.01` (el punto inferior sería un importe negativo, que no es una base de
cotización); los dos umbrales en porcentaje —el 10 y el 20 por ciento de la tarifa de primas del
art. 146.3— se prueban en la tarifa cuya aplicación da exactamente el tope y en las dos tarifas que
dan un punto porcentual por debajo y por encima (`u-0,01`, `u` y `u+0,01` sobre el tipo resultante);
y el tipo de cotización por contingencia es un parámetro del llamador que se prueba en sus dos
extremos del contrato, `0` y `1`.

Las clases de entrada declaradas por el ticket también tienen su caso: un importe negativo literal
(`-$1,234.56`), una lista de tipos vacía y otra de un solo elemento.

## Artículo 145. Cuota del Régimen General: base, aportación empresarial y aportación obrera

Los importes esperados de cada caso están calculados a mano sobre el tipo de la lista, sin ejecutar
el módulo. La cuota de cada contingencia es un producto único `money * decimal` con un solo redondeo
al céntimo, y la aportación es la suma de esos céntimos exactos (rounding notes de la spec congelada;
ADR 003 §3.c.2): el caso de los céntimos fraccionarios lo fija.

### Frontera `$0` de la base de cotización

```catala
#[test]
declaration scope Test_Ss_Quota_Base_Zero:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota
scope Test_Ss_Quota_Base_Zero:
  # Frontera inferior $0: base de cotización nula y sin horas extraordinarias. El art. 145.1 aplica
  # los tipos sobre una base que no existe, así que las tres magnitudes son $0.
  definition result.contribution_base equals $0
  definition result.overtime_remuneration equals $0
  definition result.contingency_rates equals
    [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 0.236 -- employee_rate: 0.047 -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = $0
  assertion result.employee_contribution = $0
  assertion result.total_contribution = $0
```

```catala
#[test]
declaration scope Test_Ss_Quota_Base_One_Cent:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota
scope Test_Ss_Quota_Base_One_Cent:
  # $0.01: el céntimo de base por el 23,6 por ciento da 0,00236 euros y por el 4,7 por ciento da
  # 0,00047: las dos cuotas redondean a $0.00 y la cuota total sigue en $0 (frontera superior del
  # umbral $0).
  definition result.contribution_base equals $0.01
  definition result.overtime_remuneration equals $0
  definition result.contingency_rates equals
    [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 0.236 -- employee_rate: 0.047 -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = $0
  assertion result.employee_contribution = $0
  assertion result.total_contribution = $0
```

```catala
#[test]
declaration scope Test_Ss_Quota_Zero_Base_With_Overtime:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota
scope Test_Ss_Quota_Zero_Base_With_Overtime:
  # Art. 147.2.e): con la base general a $0 y 100 euros de horas
  # extraordinarias, la base de accidentes de trabajo y enfermedades profesionales es 100 y su cuota
  # el 1,5 por ciento: 1,50 euros. La base general no las incluye, así que la aportación obrera es $0
  # (el tipo obrero de esa contingencia es 0).
  definition result.contribution_base equals $0
  definition result.overtime_remuneration equals $100
  definition result.contingency_rates equals
    [Ss_contribution_quota.SsContingencyRate { -- contingency: ProfessionalContingencies -- employer_rate: 0.015 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: true }]
  assertion result.employer_contribution = $1.50
  assertion result.employee_contribution = $0
  assertion result.total_contribution = $1.50
```

### Art. 145.1 y art. 19.4: la cuota con las cinco contingencias

```catala
#[test]
declaration scope Test_Ss_Quota_Full_Rates_Without_Overtime:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota
scope Test_Ss_Quota_Full_Rates_Without_Overtime:
  # Base 2.000,00 sin horas extraordinarias, con las cinco contingencias de un llamador de 2026 y
  # las contingencias de desempleo, Fondo de Garantía Salarial y formación profesional marcadas con
  # la base de accidentes de trabajo y enfermedades profesionales (art. 19.4, párrafos segundo y
  # tercero). Aportación empresarial: 472,00 + 110,00 + 4,00 + 12,00 + 30,00 = 628,00. Aportación
  # obrera: 94,00 + 31,00 + 0 + 2,00 + 0 = 127,00. Total: 755,00.
  definition result.contribution_base equals $2,000.00
  definition result.overtime_remuneration equals $0
  definition result.contingency_rates equals
    [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 0.236 -- employee_rate: 0.047 -- applies_to_overtime_remuneration: false };
     Ss_contribution_quota.SsContingencyRate { -- contingency: Unemployment -- employer_rate: 0.055 -- employee_rate: 0.0155 -- applies_to_overtime_remuneration: true };
     Ss_contribution_quota.SsContingencyRate { -- contingency: WageGuaranteeFund -- employer_rate: 0.002 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: true };
     Ss_contribution_quota.SsContingencyRate { -- contingency: VocationalTraining -- employer_rate: 0.006 -- employee_rate: 0.001 -- applies_to_overtime_remuneration: true };
     Ss_contribution_quota.SsContingencyRate { -- contingency: ProfessionalContingencies -- employer_rate: 0.015 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: true }]
  assertion result.employer_contribution = $628.00
  assertion result.employee_contribution = $127.00
  assertion result.total_contribution = $755.00
```

```catala
#[test]
declaration scope Test_Ss_Quota_Full_Rates_With_Overtime:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota
scope Test_Ss_Quota_Full_Rates_With_Overtime:
  # Base 2.000,00 más 300,00 de horas extraordinarias. La base de AT y EP (y la de desempleo por el
  # art. 19.4, párrafo segundo, y la de FOGASA y formación profesional por el párrafo tercero) pasa
  # a 2.300,00; la común sigue en
  # 2.000,00 porque el art. 147.2.e) excluye las horas extraordinarias. Aportación empresarial:
  # 472,00 + 126,50 + 4,60 + 13,80 + 34,50 = 651,40. Obrera: 94,00 + 35,65 + 0 + 2,30 + 0 = 131,95.
  # Total: 783,35. Es la comprobación de que la base se decide por contingencia (ADR 016 §5).
  definition result.contribution_base equals $2,000.00
  definition result.overtime_remuneration equals $300.00
  definition result.contingency_rates equals
    [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 0.236 -- employee_rate: 0.047 -- applies_to_overtime_remuneration: false };
     Ss_contribution_quota.SsContingencyRate { -- contingency: Unemployment -- employer_rate: 0.055 -- employee_rate: 0.0155 -- applies_to_overtime_remuneration: true };
     Ss_contribution_quota.SsContingencyRate { -- contingency: WageGuaranteeFund -- employer_rate: 0.002 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: true };
     Ss_contribution_quota.SsContingencyRate { -- contingency: VocationalTraining -- employer_rate: 0.006 -- employee_rate: 0.001 -- applies_to_overtime_remuneration: true };
     Ss_contribution_quota.SsContingencyRate { -- contingency: ProfessionalContingencies -- employer_rate: 0.015 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: true }]
  assertion result.employer_contribution = $651.40
  assertion result.employee_contribution = $131.95
  assertion result.total_contribution = $783.35
```

```catala
#[test]
declaration scope Test_Ss_Quota_Fractional_Cents:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota
scope Test_Ss_Quota_Fractional_Cents:
  # Base 1.234,56 sin horas extraordinarias: los cinco productos tienen fracción de céntimo. El
  # producto de cada contingencia es un importe legal con su propio redondeo (rounding notes de la
  # spec congelada; ADR 003 §3.c.2) y la suma de céntimos exactos no vuelve a redondear. Empresarial:
  # 291,36 + 67,90 + 2,47 + 7,41 + 18,52 = 387,66. Obrera: 58,02 + 19,14 + 0 + 1,23 + 0 = 78,39.
  # Total: 466,05. Agregar en `decimal` antes de redondear daría 387,64 + 78,39 = 466,03: los dos
  # céntimos de diferencia son justo lo que este caso fija, y el módulo no redondea dos veces la
  # misma magnitud.
  definition result.contribution_base equals $1,234.56
  definition result.overtime_remuneration equals $0
  definition result.contingency_rates equals
    [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 0.236 -- employee_rate: 0.047 -- applies_to_overtime_remuneration: false };
     Ss_contribution_quota.SsContingencyRate { -- contingency: Unemployment -- employer_rate: 0.055 -- employee_rate: 0.0155 -- applies_to_overtime_remuneration: true };
     Ss_contribution_quota.SsContingencyRate { -- contingency: WageGuaranteeFund -- employer_rate: 0.002 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: true };
     Ss_contribution_quota.SsContingencyRate { -- contingency: VocationalTraining -- employer_rate: 0.006 -- employee_rate: 0.001 -- applies_to_overtime_remuneration: true };
     Ss_contribution_quota.SsContingencyRate { -- contingency: ProfessionalContingencies -- employer_rate: 0.015 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: true }]
  assertion result.employer_contribution = $387.66
  assertion result.employee_contribution = $78.39
  assertion result.total_contribution = $466.05
```

### Clases de entrada declaradas: lista vacía, lista de un elemento e importes negativos

```catala
#[test]
declaration scope Test_Ss_Quota_Empty_Rates:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota
scope Test_Ss_Quota_Empty_Rates:
  # Clase `empty_and_singleton_list`, extremo vacío: sin tipos no hay cuota que aplicar sobre la
  # base aunque la base sea positiva, y la suma de una lista vacía es $0.
  definition result.contribution_base equals $2,000.00
  definition result.overtime_remuneration equals $300.00
  definition result.contingency_rates equals []
  assertion result.employer_contribution = $0
  assertion result.employee_contribution = $0
  assertion result.total_contribution = $0
```

```catala
#[test]
declaration scope Test_Ss_Quota_Single_Rate:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota
scope Test_Ss_Quota_Single_Rate:
  # Clase `empty_and_singleton_list`, extremo de un solo elemento: único tipo, el de accidentes de
  # trabajo y enfermedades profesionales. Base de 1.000,00 más 500,00 de horas extraordinarias =
  # 1.500,00, por el 1,5 por ciento = 22,50 euros.
  definition result.contribution_base equals $1,000.00
  definition result.overtime_remuneration equals $500.00
  definition result.contingency_rates equals
    [Ss_contribution_quota.SsContingencyRate { -- contingency: ProfessionalContingencies -- employer_rate: 0.015 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: true }]
  assertion result.employer_contribution = $22.50
  assertion result.employee_contribution = $0
  assertion result.total_contribution = $22.50
```

```catala
#[test]
declaration scope Test_Ss_Quota_Negative_Inputs:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota
scope Test_Ss_Quota_Negative_Inputs:
  # Clase `negative_money`: base y horas extraordinarias negativas, dato fuera de dominio del
  # llamador. Ni el art. 145 ni el art. 146 contienen cláusula de no negatividad, y una cotización no
  # es una deducción en cuota, así que la cuota conserva el signo del producto y no se acota en `$0`
  # (ADR 028 §0.2 y §1.2). Base de AT y EP: -1.234,56 - 100,00 = -1.334,56. Empresarial:
  # -291,36 + -20,02 = -311,38. Obrera: -58,02 + 0 = -58,02. Total: -369,40.
  definition result.contribution_base equals -$1,234.56
  definition result.overtime_remuneration equals -$100.00
  definition result.contingency_rates equals
    [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 0.236 -- employee_rate: 0.047 -- applies_to_overtime_remuneration: false };
     Ss_contribution_quota.SsContingencyRate { -- contingency: ProfessionalContingencies -- employer_rate: 0.015 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: true }]
  assertion result.employer_contribution = -$311.38
  assertion result.employee_contribution = -$58.02
  assertion result.total_contribution = -$369.40
```

```catala
#[test]
declaration scope Test_Ss_Quota_Negative_Overtime_Positive_Base:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota
scope Test_Ss_Quota_Negative_Overtime_Positive_Base:
  # Clase `negative_money`: base positiva con horas extraordinarias negativas. La base de AT y EP,
  # desempleo, FOGASA y formación profesional baja a 1.700,00 y la común se queda en 2.000,00. No hay
  # suelo: cada producto se calcula con el signo que le sale —aquí todos positivos, porque solo la
  # entrada es negativa— y la aportación es la suma exacta (ADR 028 §1.2).
  # Empresarial: 472,00 + 93,50 + 3,40 + 10,20 + 25,50 = 604,60. Obrera: 94,00 + 26,35 + 0 + 1,70 +
  # 0 = 122,05. Total: 726,65.
  definition result.contribution_base equals $2,000.00
  definition result.overtime_remuneration equals -$300.00
  definition result.contingency_rates equals
    [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 0.236 -- employee_rate: 0.047 -- applies_to_overtime_remuneration: false };
     Ss_contribution_quota.SsContingencyRate { -- contingency: Unemployment -- employer_rate: 0.055 -- employee_rate: 0.0155 -- applies_to_overtime_remuneration: true };
     Ss_contribution_quota.SsContingencyRate { -- contingency: WageGuaranteeFund -- employer_rate: 0.002 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: true };
     Ss_contribution_quota.SsContingencyRate { -- contingency: VocationalTraining -- employer_rate: 0.006 -- employee_rate: 0.001 -- applies_to_overtime_remuneration: true };
     Ss_contribution_quota.SsContingencyRate { -- contingency: ProfessionalContingencies -- employer_rate: 0.015 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: true }]
  assertion result.employer_contribution = $604.60
  assertion result.employee_contribution = $122.05
  assertion result.total_contribution = $726.65
```

### Fronteras del tipo de cotización por contingencia (parámetro del llamador)

```catala
#[test]
declaration scope Test_Ss_Quota_Rate_Zero:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota
scope Test_Ss_Quota_Rate_Zero:
  # Frontera inferior del tipo: 0 por 1.000,00 euros de base no genera cuota, pero la base existe.
  definition result.contribution_base equals $1,000.00
  definition result.overtime_remuneration equals $0
  definition result.contingency_rates equals
    [Ss_contribution_quota.SsContingencyRate { -- contingency: CessationOfActivity -- employer_rate: 0.0 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = $0
  assertion result.employee_contribution = $0
  assertion result.total_contribution = $0
```

```catala
#[test]
declaration scope Test_Ss_Quota_Rate_One:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota
scope Test_Ss_Quota_Rate_One:
  # Frontera superior del tipo: la fracción 1 (100 por ciento) reproduce la base como cuota. No es
  # un tipo legal, es el extremo del contrato con el llamador (ADR 003 §3.e.2).
  definition result.contribution_base equals $1,000.00
  definition result.overtime_remuneration equals $0
  definition result.contingency_rates equals
    [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 1.0 -- employee_rate: 0.0 -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = $1,000.00
  assertion result.employee_contribution = $0
  assertion result.total_contribution = $1,000.00
```

## Artículo 146.3. Ajuste de la tarifa de primas: 10 y 20 por ciento

Los dos topes del apartado 3 se prueban con la tarifa de 1,50 por ciento (0,015): la reducción
máxima la deja en 1,35 por ciento (0,0135), el aumento máximo en 1,65 por ciento (0,0165) y el
aumento por reiteración en 1,80 por ciento (0,018). Los tres puntos de frontera de cada tope se
obtienen con las tarifas 1,49, 1,50 y 1,51 por ciento, cuyas cuotas quedan a un punto porcentual de
distancia (`u-0,01`, `u` y `u+0,01`).

```catala
#[test]
declaration scope Test_Ss_Adjustment_None:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_None:
  # Art. 146.3: ni medios eficaces de prevención ni incumplimiento: el tipo de la tarifa se aplica
  # tal cual.
  definition result.tariff_rate equals 0.015
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.015
```

```catala
#[test]
declaration scope Test_Ss_Adjustment_Zero_Tariff:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Zero_Tariff:
  # Frontera $0 del tipo de la tarifa: cualquier ajuste porcentual sobre cero es cero.
  definition result.tariff_rate equals 0.0
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.0
```

```catala
#[test]
declaration scope Test_Ss_Adjustment_Reduction_Just_Below_Ten_Percent:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Reduction_Just_Below_Ten_Percent:
  # u-0,01 del tope del 10 por ciento: tarifa 1,49 por ciento, reducción 0,149 puntos → 1,341 por
  # ciento (0,01341).
  definition result.tariff_rate equals 0.0149
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.01341
```

```catala
#[test]
declaration scope Test_Ss_Adjustment_Reduction_Ten_Percent:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Reduction_Ten_Percent:
  # u del tope del 10 por ciento, en la reducción: tarifa 1,50 por ciento menos 0,15 puntos = 1,35
  # por ciento (0,0135).
  definition result.tariff_rate equals 0.015
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.0135
```

```catala
#[test]
declaration scope Test_Ss_Adjustment_Reduction_Just_Above_Ten_Percent:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Reduction_Just_Above_Ten_Percent:
  # u+0,01 del tope del 10 por ciento: tarifa 1,51 por ciento, reducción 0,151 puntos → 1,359 por
  # ciento (0,01359).
  definition result.tariff_rate equals 0.0151
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.01359
```

```catala
#[test]
declaration scope Test_Ss_Adjustment_Breach_Just_Below_Ten_Percent:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Breach_Just_Below_Ten_Percent:
  # u-0,01 del tope del 10 por ciento, en el aumento: tarifa 1,49 por ciento más 0,149 puntos →
  # 1,639 por ciento (0,01639).
  definition result.tariff_rate equals 0.0149
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.01639
```

```catala
#[test]
declaration scope Test_Ss_Adjustment_Breach_Ten_Percent:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Breach_Ten_Percent:
  # u del tope del 10 por ciento, en el aumento: tarifa 1,50 por ciento más 0,15 puntos = 1,65 por
  # ciento (0,0165). Sin reiteración no se pasa del 10 por ciento.
  definition result.tariff_rate equals 0.015
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.0165
```

```catala
#[test]
declaration scope Test_Ss_Adjustment_Breach_Just_Above_Ten_Percent:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Breach_Just_Above_Ten_Percent:
  # u+0,01 del tope del 10 por ciento: tarifa 1,51 por ciento más 0,151 puntos → 1,661 por ciento
  # (0,01661).
  definition result.tariff_rate equals 0.0151
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.01661
```

```catala
#[test]
declaration scope Test_Ss_Adjustment_Repeated_Breach_Just_Below_Twenty_Percent:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Repeated_Breach_Just_Below_Twenty_Percent:
  # u-0,01 del tope del 20 por ciento: tarifa 1,49 por ciento más 0,298 puntos → 1,788 por ciento
  # (0,01788).
  definition result.tariff_rate equals 0.0149
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals true
  assertion result.adjusted_rate = 0.01788
```

```catala
#[test]
declaration scope Test_Ss_Adjustment_Repeated_Breach_Twenty_Percent:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Repeated_Breach_Twenty_Percent:
  # u del tope del 20 por ciento, el máximo del art. 146.3 in fine: tarifa 1,50 por ciento más 0,30
  # puntos = 1,80 por ciento (0,018).
  definition result.tariff_rate equals 0.015
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals true
  assertion result.adjusted_rate = 0.018
```

```catala
#[test]
declaration scope Test_Ss_Adjustment_Repeated_Breach_Just_Above_Twenty_Percent:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Repeated_Breach_Just_Above_Twenty_Percent:
  # u+0,01 del tope del 20 por ciento: tarifa 1,51 por ciento más 0,302 puntos → 1,812 por ciento
  # (0,01812).
  definition result.tariff_rate equals 0.0151
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals true
  assertion result.adjusted_rate = 0.01812
```

### Prelación de la cadena de excepciones del art. 146.3

```catala
#[test]
declaration scope Test_Ss_Adjustment_Breach_Prevails_Over_Reduction:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Breach_Prevails_Over_Reduction:
  # Art. 146.3: la ley no prevé que la distinción por medios eficaces de prevención y el
  # incumplimiento concurran. Cuando llegan a la vez prevalece el aumento, porque el incumplimiento
  # excluye el hecho que sostiene la reducción: tarifa 1,50 por ciento más 0,15 puntos = 1,65 por
  # ciento (0,0165). La cadena de excepciones lo resuelve sin `Conflict` (AGENTS.md §1.2;
  # ADR 003 §4.3).
  definition result.tariff_rate equals 0.015
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.0165
```

```catala
#[test]
declaration scope Test_Ss_Adjustment_Repeated_Breach_Prevails_Over_Reduction:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Repeated_Breach_Prevails_Over_Reduction:
  # Art. 146.3 in fine con la concurrencia de los tres hechos: la reiteración lleva el aumento a su
  # tope del 20 por ciento aunque la empresa alegue medios eficaces de prevención. Tarifa 1,50 por
  # ciento más 0,30 puntos = 1,80 por ciento (0,018).
  definition result.tariff_rate equals 0.015
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals true
  assertion result.adjusted_rate = 0.018
```

```catala
#[test]
declaration scope Test_Ss_Adjustment_Repeated_Breach_Without_Breach:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment
scope Test_Ss_Adjustment_Repeated_Breach_Without_Breach:
  # Art. 146.3 in fine: la reiteración presupone el incumplimiento. Una reiteración declarada sin
  # incumplimiento es un dato fuera de contrato del llamador y no ajusta el tipo, que se queda como
  # el de la tarifa.
  definition result.tariff_rate equals 0.015
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals true
  assertion result.adjusted_rate = 0.015
```
