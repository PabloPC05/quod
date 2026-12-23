> Module Differential_deductions_2025
> Using Fiscal_types

# Ley 35/2006 (LIRPF) — Arts. 79 a 81 bis; y Real Decreto 439/2007 (RIRPF) — Arts. 60 y 60 bis. Deducciones sobre la cuota diferencial

El artículo 79 define la cuota diferencial como el resultado de minorar la cuota líquida total del Impuesto en una lista de importes. Este módulo modela tres de ellos —la deducción por doble imposición internacional del artículo 80, la deducción por maternidad del artículo 81 y las deducciones por familia numerosa o personas con discapacidad a cargo del artículo 81 bis— junto con los artículos 60 y 60 bis del RIRPF, que fijan su procedimiento y las reglas de cómputo mensual.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md` (LIRPF) y `sources/lirpf_35_2006/2025/BOE-A-2007-6820.md` (RIRPF). Ninguno de sus preceptos tiene reformas con efectos 2027-01-01 (`sources/README.md`), así que la versión fijada es la redacción vigente durante 2025. Se omiten las notas `<small>` de consolidación, que son historial de reformas y no texto articulado.

Decisiones de modelado que la letra de la ley no cierra, y que se aplican aquí:

1. **Cómputo mensual.** Las tres deducciones se calculan «de forma proporcional al número de meses» y el RIRPF fija cómo se cuentan esos meses a partir de hechos mensuales (la situación el último día de cada mes, el alta en cualquier día del mes, los meses completos de gasto de custodia). Este módulo no reconstruye esos hechos: el llamador aporta el número de meses ya contado con esas reglas en `months_with_entitlement`, `custody_expense_months` y `months_meeting_requirements`.
2. **Ventana de tres años del art. 81.1.** `entitlement_start_date` es la fecha de nacimiento o, en adopción, acogimiento y delegación de guarda, la de inscripción en el Registro Civil o de la resolución judicial o administrativa (art. 81.1, párrafos primero y segundo, y RIRPF 60.1, párrafo segundo). Los tres años se computan con `Fiscal_types.CompletedAge` a la fecha de devengo, convención del ADR 001: la deducción alcanza hasta el día anterior al tercer aniversario, que es «hasta que el menor alcance los tres años de edad».
3. **Tipo medio efectivo del art. 80.2.** «El tipo de gravamen se expresará con dos decimales»: se devuelve como fracción en [0, 1] con cuatro decimales, que es la misma magnitud que expresar el porcentaje con dos, y es la unidad única del proyecto (ADR 003 §3.e.2 y divergencia D-4), igual que el tipo del art. 63.2 de `State_gross_tax` y el del art. 86.1 de `Withholdings`. La ley no dice cómo se alcanzan esos dos decimales; para este artículo la evidencia oficial es el **truncamiento**: el ejemplo del Manual Práctico de Renta 2025, capítulo 18, publica `17,10 %` para un cociente exacto de 17,1087… %, que redondeado a dos decimales daría 17,11 % (ADR 003 §3.e.1 y §3.e.6, con la URL del ejemplo).
4. **Reparto de la cuota líquida y diferenciación de tipos del art. 80.2.** El precepto divide «la cuota líquida total» —que el art. 79 define como la suma de las cuotas líquidas estatal y autonómica— por «la base liquidable», y ordena «diferenciar el tipo de gravamen que corresponda a las rentas generales y del ahorro». El Manual Práctico de Renta 2025, capítulo 18, B.1 y B.2, concreta el cociente repartiendo antes la cuota líquida total entre los dos tipos de renta en proporción a sus cuotas íntegras: cuota líquida total × (cuota íntegra del tipo ÷ cuota íntegra total) ÷ base liquidable del tipo. `InternationalDoubleTaxation` reproduce esa operación y se invoca una vez por cada tipo de renta gravada fuera de España, con la cuota íntegra y la base liquidable de ese tipo; el integrador suma los importes. La otra lectura —un solo tipo calculado con los totales y aplicado a toda la base extranjera— no atiende a esa orden de diferenciación. Como la parte autonómica de la cuota íntegra es materia de la Oleada 2, entra como `input` ya sumada a la estatal.
5. **Parte de base liquidable gravada en el extranjero (art. 80.1 b) y Manual, B.3 y B.4).** No se recibe como dato: el Manual la obtiene «aplicando la reducción que proporcionalmente corresponde a los rendimientos obtenidos en el extranjero e integrados en la base liquidable», es decir, base liquidable del tipo de renta × rentas obtenidas y gravadas en el extranjero ÷ componentes positivos de la base imponible de ese tipo. Con todos los componentes positivos y sin reducciones esa proporción devuelve la renta extranjera íntegra, que es el resultado que el Manual publica para la base del ahorro.
6. **Cocientes con denominador cero en el art. 80.2.** El precepto divide por la base liquidable y la proporción del reparto por la cuota íntegra total, y no prevé ningún denominador nulo. No se inventa un tipo: con base liquidable `$0` —o con cuota íntegra total `$0`, en que la proporción del reparto no existe— el tipo medio es `Absent` —un tipo cero afirmaría un gravamen que la ley no establece— y el límite de la letra b) es `$0`, porque la parte de base gravada en el extranjero es una parte de una base nula (ADR 003 §3.e.4 y divergencia D-5). Con componentes positivos `$0` no hay renta integrada en la base y la parte gravada en el extranjero es `$0`, no un cociente.
7. **Abono anticipado (arts. 81.4 y 81 bis.3; RIRPF 60.5.3.º y 60 bis.5.3.º).** Cuando se solicita el abono anticipado, la deducción no minora la cuota diferencial y la diferencia entre la deducción y lo percibido se regulariza en la declaración. Los *scopes* devuelven la deducción legal en un campo y, aparte, el importe que minora la cuota diferencial: sin abono anticipado coincide con la deducción; con abono anticipado es la diferencia, que puede ser negativa (cantidades percibidas en exceso, que se ingresan).
8. **Prorrateo (art. 81 bis.1, párrafo octavo, y RIRPF 60.4).** `taxpayers_sharing_deduction` es el número de contribuyentes con derecho a la deducción respecto del mismo descendiente, ascendiente, familia numerosa o menor de tres años; el importe se reparte por partes iguales. La cesión del derecho del art. 81 bis.4 y del RIRPF 60 bis.5 no se modela (ver §6).
9. **Límite de cotizaciones (art. 81 bis.2 y RIRPF 60 bis.1).** Entra por persona en `social_security_contributions` y ya referido a las cotizaciones devengadas con posterioridad al momento en que se cumplen los requisitos y por sus importes íntegros, sin bonificaciones, como fija el RIRPF. No se aplica a los contribuyentes que perciben las prestaciones del párrafo séptimo del art. 81 bis.1.
10. **Redondeos.** No hay regla de redondeo del BOE para estos preceptos: rige el redondeo nativo de `money` de `src/core/fiscal_types.catala_en.md` §4, que redondea a céntimos en cada operación. Las cuantías del art. 81 y del art. 81 bis que se prorratean por meses y por cotitulares se componen en `decimal` y se redondean una sola vez (ADR 003 §3.c, divergencia D-3b); las del art. 81 bis.1 a) a d) y el incremento de 600 euros por hijo que excede del mínimo siguen la misma composición, y el incremento del 100 por ciento de la categoría especial se aplica a la cuantía base ya redondeada una sola vez, de modo que no añade un redondeo; el límite de cotizaciones del apartado 2 compara esa misma cuantía con las cotizaciones, que son a su vez un importe legal en `money`, y tampoco añade ninguno (ADR 003 §3.b y §3.c.2). Con las cuantías que fija la ley la cadena anterior —`$1,200.00 * (decimal of meses) / 12 / cotitulares`— solo era exacta por casualidad: 1.200, 2.400 y 600 euros entre 12 son 100, 200 y 50 euros exactos, así que el primer redondeo nunca llegaba a desviarse y el error quedaba latente hasta que un importe no divisible por 12 entrara en la fórmula (barrido de la divergencia D-3b, ADR 003).

## 1. Estructuras propias del módulo

Ningún tipo de `Fiscal_types` describe a estas personas: los registros de este módulo llevan solo los hechos que los arts. 81 y 81 bis necesitan, más el cómputo mensual, el número de contribuyentes con derecho y el límite de cotizaciones. Los hechos que ya calcula `Minimo_personal` —tener derecho al mínimo por descendientes del art. 58 o al mínimo por ascendientes del art. 59— entran como condición booleana por persona, no se recalculan aquí.

```catala-metadata
declaration structure MaternityChild2025:
  data entitlement_start_date content date
  data entitled_to_descendants_minimum content boolean
  data unemployment_benefit_at_birth content boolean
  data social_security_registered_at_birth content boolean
  data social_security_registered_later_with_30_days content boolean
  data months_with_entitlement content integer
  data custody_expenses content money
  data custody_expense_months content integer
  data taxpayers_sharing_deduction content integer

declaration enumeration DisabledRelativeKind2025:
  -- Descendant
  -- Ascendant

declaration structure DisabledRelative2025:
  data relative_kind content DisabledRelativeKind2025
  data disability_level content Fiscal_types.DisabilityLevel
  data entitled_to_family_minimum content boolean
  data months_meeting_requirements content integer
  data social_security_contributions content money
  data taxpayers_sharing_deduction content integer

declaration structure LargeFamilySituation2025:
  data large_family_member content boolean
  data separated_or_unmarried_ascendant_with_two_children content boolean
  data special_category content boolean
  data children_exceeding_minimum_number content integer
  data months_meeting_requirements content integer
  data social_security_contributions content money
  data taxpayers_sharing_deduction content integer

declaration structure DisabledSpouse2025:
  data spouse_disability_level content Fiscal_types.DisabilityLevel
  data spouse_legally_separated content boolean
  data spouse_non_exempt_annual_income content money
  data spouse_generates_disability_relative_deduction content boolean
  data months_meeting_requirements content integer
  data social_security_contributions content money
  data taxpayers_sharing_deduction content integer
```

`MaternityChild.custody_expenses` es el gasto efectivo no subvencionado en guarderías o centros de educación infantil autorizados del art. 81.2, sin incluir los importes que sean rendimientos del trabajo en especie exentos por las letras b) o d) del art. 42.3, que la propia ley excluye del concepto. `DisabledRelative.entitled_to_family_minimum` es tener derecho al mínimo por descendientes (letra a) o al mínimo por ascendientes (letra b) del art. 81 bis.1, respectivamente. `LargeFamilySituation.special_category` solo tiene sentido cuando `large_family_member` es cierto: el ascendiente separado legalmente o sin vínculo matrimonial del art. 81 bis.1.c) no es familia numerosa y no admite ese incremento.

## 2. Artículo 79. Cuota diferencial

###### Artículo 79. Cuota diferencial.

La cuota diferencial será el resultado de minorar la cuota líquida total del impuesto, que será la suma de las cuotas líquidas, estatal y autonómica, en los siguientes importes:

a) La deducción por doble imposición internacional prevista en el artículo 80 de esta Ley.

b) Las deducciones a que se refieren el artículo 91.10 y el artículo 92.4 de esta Ley.

c) Las retenciones a que se refiere el apartado 11 del artículo 99 de esta Ley.

d) Cuando el contribuyente adquiera su condición por cambio de residencia, las retenciones e ingresos a cuenta a que se refiere el apartado 8 del artículo 99 de esta Ley, así como las cuotas satisfechas del Impuesto sobre la Renta de no Residentes y devengadas durante el período impositivo en que se produzca el cambio de residencia.

e) Las retenciones, los ingresos a cuenta y los pagos fraccionados previstos en esta Ley y en sus normas reglamentarias de desarrollo.

El precepto no se modela: la cuota diferencial es la suma agregada de las deducciones y retenciones de cinco letras, y solo la letra a) es de este módulo. Las retenciones e ingresos a cuenta de las letras c), d) y e) corresponden a `Withholdings` (art. 99 LIRPF) y las deducciones de la letra b) a los arts. 91 y 92, que no son de este ticket. La letra b) remite además al «artículo 91.10», apartado que en la redacción fijada no contiene una deducción: la deducción por el impuesto satisfecho en el extranjero sobre dividendos está en el art. 91.9 y en el art. 92.4.1.º, de modo que la remisión del art. 79 está desfasada respecto de la numeración vigente. Esa divergencia se deja documentada aquí y no se resuelve por analogía. La agregación de la cuota diferencial es del integrador del Modelo 100.

## 3. Artículo 80. Deducción por doble imposición internacional

###### Artículo 80. Deducción por doble imposición internacional.

1\. Cuando entre las rentas del contribuyente figuren rendimientos o ganancias patrimoniales obtenidos y gravados en el extranjero, se deducirá la menor de las cantidades siguientes:

a) El importe efectivo de lo satisfecho en el extranjero por razón de un impuesto de naturaleza idéntica o análoga a este impuesto o al Impuesto sobre la Renta de no Residentes sobre dichos rendimientos o ganancias patrimoniales.

b) El resultado de aplicar el tipo medio efectivo de gravamen a la parte de base liquidable gravada en el extranjero.

2\. A estos efectos, el tipo medio efectivo de gravamen será el resultado de multiplicar por 100 el cociente obtenido de dividir la cuota líquida total por la base liquidable. A tal fin, se deberá diferenciar el tipo de gravamen que corresponda a las rentas generales y del ahorro, según proceda. El tipo de gravamen se expresará con dos decimales.

3\. Cuando se obtengan rentas en el extranjero a través de un establecimiento permanente se practicará la deducción por doble imposición internacional prevista en este artículo, y en ningún caso resultará de aplicación lo dispuesto en el artículo 22 de la Ley del Impuesto sobre Sociedades.

```catala-metadata
declaration scope InternationalDoubleTaxation2025:
  input foreign_tax_paid content money
  input net_tax_liability content money
  input total_gross_tax content money
  input income_type_gross_tax content money
  input taxable_base content money
  input positive_income_components content money
  input foreign_income content money
  output foreign_taxed_taxable_base content money
  output effective_average_tax_rate content optional of decimal
  output effective_rate_limit content money
  output international_double_taxation_deduction content money
```

```catala
scope InternationalDoubleTaxation2025:
  # Art. 80.1 b): «el resultado de aplicar el tipo medio efectivo de gravamen a la
  # parte de base liquidable gravada en el extranjero». Esa parte se obtiene, según
  # el Manual Práctico de Renta 2025, capítulo 18, B.3 y B.4, «aplicando la reducción
  # que proporcionalmente corresponde a los rendimientos obtenidos en el extranjero
  # e integrados en la base liquidable»: base liquidable del tipo de renta × rentas
  # obtenidas y gravadas en el extranjero ÷ componentes positivos de la base
  # imponible de ese tipo (decisión 5). La cadena se hace en `decimal` y se convierte
  # a `money` una sola vez (ADR 003 §3.c.1). Con componentes positivos nulos no hay
  # renta integrada en la base y la proporción no existe: `$0`, no un cociente.
  # Con base liquidable nula o negativa (arts. 48.a y 50.3) tampoco hay parte de
  # base gravada en el extranjero que someter al art. 80.1.b): `$0`.
  label foreign_taxed_taxable_base_art_80_1_b
  definition foreign_taxed_taxable_base equals
    if positive_income_components <= $0 or taxable_base <= $0 then $0
    else
      $1.00 *
        ((decimal of (Money.max of $0, taxable_base)) * (decimal of (Money.max of $0, foreign_income))
          / (decimal of (Money.max of $0, positive_income_components)))

  # Art. 80.2: el tipo medio efectivo es el cociente entre la cuota líquida total y
  # la base liquidable, repartida aquella entre los tipos de renta en proporción a
  # sus cuotas íntegras (Manual, cap. 18, B.1 y B.2; decisión 4):
  #   cuota líquida total × (cuota íntegra del tipo ÷ cuota íntegra total)
  #   ÷ base liquidable del tipo × 100
  # «Se expresará con dos decimales» y el ejemplo oficial publica el truncamiento:
  # 17,1087… % se publica como 17,10 % (decisión 3 y ADR 003 §3.e.1). Se devuelve la
  # fracción en [0, 1] con cuatro decimales, que son los dos decimales del porcentaje
  # (ADR 003 §3.e.2 y divergencia D-4), igual que
  # `State_gross_tax.StateGeneralScale.general_average_tax_rate` y
  # `Withholdings.EmploymentWithholdingRate.general_withholding_rate`. Con base
  # liquidable cero, o con cuota íntegra total cero —el reparto no existe—, la ley no
  # fija ningún tipo: `Absent`, no `0.0` (ADR 003 §3.e.4 y divergencia D-5). Lo
  # mismo con base liquidable negativa (art. 50.3): un tipo negativo daría, por
  # producto de dos negativos, una deducción positiva falsa.
  # `integer of` sobre un `decimal` trunca hacia cero
  # (`src/core/fiscal_types.catala_en.md` §4.5), que es la operación que hace el
  # truncamiento del porcentaje: se pasa el porcentaje a centésimas, se trunca a
  # entero y se devuelve la fracción.
  # La aritmética va en una sola expresión y no en un `internal`: un `internal` de
  # este *scope* se evalúa aunque la rama que lo usa no se tome, y aquí el
  # denominador puede ser cero legítimamente.
  label effective_average_tax_rate_art_80_2
  definition effective_average_tax_rate equals
    if taxable_base <= $0 or total_gross_tax <= $0 then Absent
    else
      Present content
        ((decimal of
            (integer of
              (((decimal of (Money.max of $0, net_tax_liability)) * (decimal of (Money.max of $0, income_type_gross_tax))
                  * 100.0)
                / ((decimal of (Money.max of $0, total_gross_tax)) * (decimal of (Money.max of $0, taxable_base)))
                * 100.0)))
          / 10000.0)

  # Art. 80.1 b): el resultado de aplicar el tipo medio efectivo de gravamen a la
  # parte de base liquidable gravada en el extranjero. Sin tipo medio (base
  # liquidable o cuota íntegra total cero) no hay parte de base gravada en el
  # extranjero que deducir: esa parte es una parte de una base nula, de modo que el
  # importe de la letra b) es `$0`.
  label effective_rate_limit_art_80_1_b
  definition effective_rate_limit equals
    match effective_average_tax_rate with pattern
    -- Absent: $0
    -- Present content rate: (Money.max of $0, foreign_taxed_taxable_base) * (Decimal.max of 0.0, rate)

  # Art. 80.1: «se deducirá la menor de las cantidades siguientes».
  label international_double_taxation_deduction_art_80_1
  definition international_double_taxation_deduction equals
    Money.min of (Money.max of $0, foreign_tax_paid), (Money.max of $0, effective_rate_limit)
```

`foreign_tax_paid` es el importe de la letra a) y `foreign_taxed_taxable_base`, ya calculado, el de la letra b); si el contribuyente no tiene rentas obtenidas y gravadas en el extranjero, entran a `$0` `foreign_tax_paid` y `foreign_income` y la deducción es `$0`, que es el supuesto en que el art. 80.1 no se activa. `net_tax_liability` es la cuota líquida total del art. 79 —suma de las cuotas líquidas estatal y autonómica—, `total_gross_tax` la cuota íntegra total —suma de las cuotas íntegras general y del ahorro, estatal y autonómica—, `income_type_gross_tax` la cuota íntegra del tipo de renta de que se trate y `taxable_base` su base liquidable (decisión 4). `foreign_income` son las rentas obtenidas y gravadas en el extranjero integradas en la base imponible de ese tipo de renta y `positive_income_components` los componentes positivos de esa misma base imponible (decisión 5); la precondición es que `foreign_income` no supere a `positive_income_components`, y su incumplimiento es un error de quien llama, no un supuesto regulado (ADR 003 §4.4). El art. 80.3 se cumple sin regla añadida: obtenida la renta a través de un establecimiento permanente se aplica este mismo artículo y no el art. 22 de la Ley del Impuesto sobre Sociedades, que no es materia de este módulo.

## 4. Artículo 81. Deducción por maternidad

###### Artículo 81. Deducción por maternidad.

1\. Las mujeres con hijos menores de tres años con derecho a la aplicación del mínimo por descendientes previsto en el artículo 58 de esta ley, que en el momento del nacimiento del menor perciban prestaciones contributivas o asistenciales del sistema de protección de desempleo, o que en dicho momento o en cualquier momento posterior estén dadas de alta en el régimen correspondiente de la Seguridad Social o mutualidad con un período mínimo, en este último caso, de 30 días cotizados, podrán minorar la cuota diferencial de este Impuesto hasta en 1.200 euros anuales por cada hijo menor de tres años hasta que el menor alcance los tres años de edad. En los supuestos de adopción o acogimiento, tanto preadoptivo como permanente, la deducción se podrá practicar, con independencia de la edad del menor, durante los tres años siguientes a la fecha de la inscripción en el Registro Civil.

Cuando la inscripción no sea necesaria, la deducción se podrá practicar durante los tres años posteriores a la fecha de la resolución judicial o administrativa que la declare.

En caso de fallecimiento de la madre, o cuando la guarda y custodia se atribuya de forma exclusiva al padre o, en su caso, a un tutor, siempre que cumpla los requisitos previstos en este artículo, este tendrá derecho a la práctica de la deducción pendiente.

2\. El importe de la deducción a que se refiere el apartado 1 anterior se podrá incrementar hasta en 1.000 euros adicionales cuando el contribuyente que tenga derecho a la misma hubiera satisfecho en el período impositivo gastos de custodia del hijo menor de tres años en guarderías o centros de educación infantil autorizados.

En el período impositivo en que el hijo menor cumpla tres años, el incremento previsto en este apartado podrá resultar de aplicación respecto de los gastos incurridos con posterioridad al cumplimiento de dicha edad hasta el mes anterior a aquel en el que pueda comenzar el segundo ciclo de educación infantil.

A estos efectos se entenderán por gastos de custodia las cantidades satisfechas a guarderías y centros de educación infantil por la preinscripción y matrícula de dichos menores, la asistencia, en horario general y ampliado, y la alimentación, siempre que se hayan producido por meses completos y no tuvieran la consideración de rendimientos del trabajo en especie exentos por aplicación de lo dispuesto en las letras b) o d) del apartado 3 del artículo 42 de esta ley.

3\. La deducción prevista en el apartado 1 anterior se calculará de forma proporcional al número de meses del periodo impositivo posteriores al momento en el que se cumplen los requisitos señalados en el apartado 1 anterior, en los que la mujer tenga derecho al mínimo por descendientes por ese menor de tres años, siempre que durante dichos meses no se perciba por ninguno de los progenitores en relación con dicho descendiente el complemento de ayuda para la infancia previsto en la Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital.

Cuando tenga derecho a la deducción en relación con ese descendiente por haberse dado de alta en la Seguridad Social o mutualidad con posterioridad al nacimiento del menor, la deducción correspondiente al mes en el que se cumpla el período de cotización de 30 días al que se refiere el apartado 1 anterior, se incrementará en 150 euros.

El incremento de la deducción previsto en el apartado 2 anterior se calculará de forma proporcional al número de meses en que se cumplan de forma simultánea los requisitos de los apartados 1 y 2 anteriores, salvo el relativo a que sea menor de tres años en los meses a los que se refiere el segundo párrafo del apartado 2 anterior, y tendrá como límite el importe total del gasto efectivo no subvencionado satisfecho en dicho período a la guardería o centro educativo en relación con ese hijo.

4\. Se podrá solicitar a la Agencia Estatal de Administración Tributaria el abono del importe de la deducción previsto en el apartado 1 anterior de forma anticipada. En estos supuestos, no se minorará la cuota diferencial del impuesto.

5\. Reglamentariamente se regularán el procedimiento y las condiciones para tener derecho a la práctica de esta deducción, los supuestos en que se pueda solicitar de forma anticipada su abono y las obligaciones de información a cumplir por las guarderías o centros infantiles.

### RIRPF, artículo 60

###### Artículo 60. Procedimiento para la práctica de la deducción por maternidad y su pago anticipado y para la aplicación del incremento de dicha deducción.

1\. Las mujeres con hijos menores de tres años con derecho a la aplicación del mínimo por descendientes previsto en el artículo 58 de la Ley del Impuesto, que en el momento del nacimiento del menor perciban prestaciones contributivas o asistenciales del sistema de protección de desempleo, o que en dicho momento o en cualquier momento posterior estén dadas de alta en el régimen correspondiente de la Seguridad Social o mutualidad con un período mínimo, en este último caso, de 30 días cotizados, podrán aplicar la deducción por maternidad regulada en el apartado 1 del artículo 81 de Ley del Impuesto.

A efectos de lo dispuesto en el párrafo anterior, en los supuestos de adopción, acogimiento permanente o delegación de guarda para la convivencia se atenderá a la fecha de su inscripción en el Registro Civil en lugar de la fecha de nacimiento del menor. Cuando la inscripción no sea necesaria, se atenderá a la fecha de la resolución judicial o administrativa que la declare.

El incremento de la deducción previsto en el apartado 2 del artículo 81 de la Ley del Impuesto se aplicará proporcionalmente al número de meses en que se cumplan de forma simultánea los requisitos de los apartados 1 y 2 del citado artículo. No obstante, en el período impositivo en que el hijo menor cumpla tres años, el número de meses de dicho ejercicio se ampliará, en caso de cumplimiento del resto de requisitos, a los meses posteriores al cumplimiento de dicha edad hasta el mes anterior a aquél en el que pueda comenzar el segundo ciclo de educación infantil.

El referido incremento tendrá como límite anual para cada hijo el importe anual total del gasto efectivo no subvencionado satisfecho en dicho período a la guardería o centro educativo en relación con ese hijo, sea o no por meses completos.

A efectos de determinar el importe total del gasto efectivo no subvencionado satisfecho, se considerará tanto el importe pagado por la madre o el contribuyente con derecho al referido incremento, como el satisfecho por el otro progenitor, adoptante, tutor, guardador con fines de adopción o acogedor.

2\. A efectos del cómputo del número de meses para el cálculo del importe de la deducción o el incremento a que se refiere el apartado anterior se tendrán en cuenta las siguientes reglas:

1.ª La determinación de los hijos se realizará de acuerdo con su situación el último día de cada mes.

2.ª A los efectos del cálculo de la deducción, se computará el mes correspondiente al momento en el que se cumplan los requisitos previstos en el apartado 1 del artículo 81 de la Ley del Impuesto.

3.ª A los efectos del incremento de la deducción por maternidad, los meses a tomar en consideración serán exclusivamente aquéllos en los que los gastos abonados se efectúen por mes completo. A estos efectos, se entenderán incluidos los meses contratados por completo aun cuando parte de los mismos tengan el carácter de no lectivos.

3\. Cuando tenga lugar la adopción de un menor que hubiera estado en régimen de acogimiento o de delegación de guarda para la convivencia preadoptiva, o se produzca un cambio en la situación del acogimiento, la deducción por maternidad se practicará durante el tiempo que reste hasta agotar el plazo máximo de los tres años a que se refiere el apartado 1 del artículo 81 de la Ley del Impuesto.

4\. En el supuesto de existencia de varios contribuyentes con derecho a la aplicación de la deducción por maternidad o su incremento respecto del mismo acogido¸menor cuya guarda ha sido delegada para la convivencia preadoptiva o tutelado, su importe se prorrateará entre ellos por partes iguales.

La regularización del abono anticipado que ordena el RIRPF 60.5.3.º:

3.º Cuando el importe de la deducción por maternidad no se correspondiera con el de su abono anticipado, los contribuyentes deberán regularizar tal situación en su declaración por este Impuesto. En el supuesto de contribuyentes no obligados a declarar deberán comunicar, a estos efectos, a la Administración tributaria la información que determine la persona titular del Ministerio de Hacienda y Función Pública, quien asimismo establecerá el lugar, forma y plazo de su presentación.

```catala-metadata
declaration scope MaternityDeduction2025:
  input accrual_date content date
  input children content list of MaternityChild2025
  input advance_payment_requested content boolean
  input advance_payment_received content money
  internal children_meeting_requirements_except_age content list of MaternityChild2025
  internal children_generating_maternity_deduction content list of MaternityChild2025
  output maternity_deduction content money
  output maternity_custody_increment content money
  output total_maternity_deduction content money
  output maternity_deduction_against_final_tax_due content money
```

```catala
scope MaternityDeduction2025:
  # Art. 81.1, párrafo primero: «Las mujeres con hijos menores de tres años con
  # derecho a la aplicación del mínimo por descendientes» que en el momento del
  # nacimiento perciban prestaciones del sistema de protección del desempleo, o
  # que en ese momento o en cualquier momento posterior estén dadas de alta en la
  # Seguridad Social o mutualidad con 30 días cotizados cuando el alta sea
  # posterior al nacimiento. El llamador fija el alta posterior sólo cuando
  # concurren el alta y los 30 días.
  definition children_meeting_requirements_except_age equals
    list of child among children such that
      child.entitled_to_descendants_minimum
      and (child.unemployment_benefit_at_birth
        or child.social_security_registered_at_birth
        or child.social_security_registered_later_with_30_days)

  # Art. 81.1: la deducción dura «hasta que el menor alcance los tres años de
  # edad»; en adopción y acogimiento, «con independencia de la edad del menor,
  # durante los tres años siguientes a la fecha de la inscripción en el Registro
  # Civil» o de la resolución que la declare (párrafos primero y segundo: la
  # resolución, cuando la inscripción no sea necesaria). Los años cumplidos
  # desde entitlement_start_date se computan como en Fiscal_types.CompletedAge.
  label children_generating_deduction_art_81_1
  definition children_generating_maternity_deduction equals
    list of child among children_meeting_requirements_except_age such that
      (output of Fiscal_types.CompletedAge with {
        -- birth_date: child.entitlement_start_date
        -- reference_date: accrual_date
      }).completed_age < 3

  # Art. 81.1 y 81.3, párrafo primero: hasta 1.200 euros anuales por cada hijo
  # menor de tres años, proporcionales al número de meses en que se cumplen los
  # requisitos. Art. 81.3, párrafo segundo: la deducción del mes en que se completa
  # el período de 30 días cotizados se incrementa en 150 euros. RIRPF 60.4: el
  # importe se prorratea por partes iguales entre los contribuyentes con derecho.
  # La cuantía por hijo es una sola magnitud —el importe anual del art. 81.1
  # prorrateado por meses y por cotitulares—, así que la cadena se compone en
  # `decimal` y se redondea una sola vez, al convertir los euros a `money`
  # (`$1.00 * …`), como exige el ADR 003 §3.c.1 y §3.c.3 y con ello se cierra la
  # divergencia D-3b: `$1,200.00 * (decimal of meses) / 12 / cotitulares`
  # redondeaba en la división por 12 y otra vez en la del prorrateo.
  label maternity_deduction_art_81_1_and_81_3
  definition maternity_deduction equals
    Money.sum of (map each child among children_generating_maternity_deduction to
      let amount_in_euros equals
        (1200.0 * (Decimal.max of 0.0, (decimal of child.months_with_entitlement)) / 12.0
          + (if child.social_security_registered_later_with_30_days then 150.0 else 0.0))
        / (Decimal.max of 1.0, (decimal of child.taxpayers_sharing_deduction))
      in Money.max of $0, ($1.00 * amount_in_euros))

  # Art. 81.2 y 81.3, párrafo tercero, y RIRPF 60.1: incremento de hasta 1.000
  # euros anuales, proporcional a los meses en que se cumplen a la vez los
  # requisitos de los apartados 1 y 2 y con el límite del gasto efectivo no
  # subvencionado satisfecho por ese hijo. Los meses posteriores al cumplimiento
  # de los tres años que admite el segundo párrafo del apartado 2 entran en
  # custody_expense_months, no en months_with_entitlement. Igual que en el art.
  # 81.1, la cadena —meses, tope del gasto y prorrateo— se compone en `decimal` y
  # el único redondeo es el de la conversión a `money` (ADR 003 §3.c y D-3b).
  label maternity_custody_increment_art_81_2
  definition maternity_custody_increment equals
    Money.sum of (map each child among children_meeting_requirements_except_age to
      let amount_in_euros equals
        Decimal.min of
          (1000.0 * (Decimal.max of 0.0, (decimal of child.custody_expense_months)) / 12.0),
          (decimal of (Money.max of $0, child.custody_expenses))
      in Money.max of $0, ($1.00 * (amount_in_euros / (Decimal.max of 1.0, (decimal of child.taxpayers_sharing_deduction)))))

  label total_maternity_deduction_art_81
  definition total_maternity_deduction equals
    maternity_deduction + maternity_custody_increment

  # Art. 81.4: con abono anticipado «no se minorará la cuota diferencial»; RIRPF
  # 60.5.3.º obliga a regularizar en la declaración la diferencia entre la
  # deducción y lo percibido.
  label maternity_deduction_reduces_final_tax_due_art_81_4
  definition maternity_deduction_against_final_tax_due equals
    total_maternity_deduction

  label advance_payment_regularization_art_81_4
  exception maternity_deduction_reduces_final_tax_due_art_81_4
  definition maternity_deduction_against_final_tax_due
  under condition advance_payment_requested
  consequence equals
    (Money.max of $0, total_maternity_deduction) - (Money.max of $0, advance_payment_received)
```

El párrafo tercero del art. 81.1 —fallecimiento de la madre o atribución exclusiva de la guarda y custodia al padre o a un tutor, que «tendrá derecho a la práctica de la deducción pendiente»— identifica a la persona que aplica la deducción, no la cuantía: quien llama al *scope* aporta los requisitos y los meses del contribuyente que la practica. La exclusión del complemento de ayuda para la infancia del art. 81.3, párrafo primero, se aplica al contar los meses: los meses en que alguno de los progenitores lo percibe no entran en `months_with_entitlement`.

## 5. Artículo 81 bis. Deducciones por familia numerosa o personas con discapacidad a cargo

###### Artículo 81 bis. Deducciones por familia numerosa o personas con discapacidad a cargo.

1\. Los contribuyentes que realicen una actividad por cuenta propia o ajena por la cual estén dados de alta en el régimen correspondiente de la Seguridad Social o mutualidad podrán minorar la cuota diferencial del impuesto en las siguientes deducciones:

a) Por cada descendiente con discapacidad con derecho a la aplicación del mínimo por descendientes previsto en el artículo 58 de esta Ley, hasta 1.200 euros anuales.

b) Por cada ascendiente con discapacidad con derecho a la aplicación del mínimo por ascendientes previsto en el artículo 59 de esta Ley, hasta 1.200 euros anuales.

c) Por ser un ascendiente, o un hermano huérfano de padre y madre, que forme parte de una familia numerosa conforme a la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas, o por ser un ascendiente separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo previsto en el artículo 58 de esta Ley, hasta 1.200 euros anuales. En caso de familias numerosas de categoría especial, esta deducción se incrementará en un 100 por ciento. Este incremento no se tendrá en cuenta a efectos del límite a que se refiere el apartado 2 de este artículo.

La cuantía de la deducción a que se refiere el párrafo anterior se incrementará hasta en 600 euros anuales por cada uno de los hijos que formen parte de la familia numerosa que exceda del número mínimo de hijos exigido para que dicha familia haya adquirido la condición de familia numerosa de categoría general o especial, según corresponda. Este incremento no se tendrá en cuenta a efectos del límite a que se refiere el apartado 2 de este artículo.

d) Por el cónyuge no separado legalmente con discapacidad, siempre que no tenga rentas anuales, excluidas las exentas, superiores a 8.000 euros ni genere el derecho a las deducciones previstas en las letras a) y b) anteriores, hasta 1.200 euros anuales.

Asimismo podrán minorar la cuota diferencial del impuesto en las deducciones previstas anteriormente los contribuyentes que perciban prestaciones contributivas y asistenciales del sistema de protección del desempleo, pensiones abonadas por el Régimen General y los Regímenes especiales de la Seguridad Social o por el Régimen de Clases Pasivas del Estado, así como los contribuyentes que perciban prestaciones análogas a las anteriores reconocidas a los profesionales no integrados en el régimen especial de la Seguridad Social de los trabajadores por cuenta propia o autónomos por las mutualidades de previsión social que actúen como alternativas al régimen especial de la Seguridad Social mencionado, siempre que se trate de prestaciones por situaciones idénticas a las previstas para la correspondiente pensión de la Seguridad Social.

Cuando dos o más contribuyentes tengan derecho a la aplicación de alguna de las anteriores deducciones respecto de un mismo descendiente, ascendiente o familia numerosa, su importe se prorrateará entre ellos por partes iguales, sin perjuicio de lo dispuesto en el apartado 4 de este artículo.

2\. Las deducciones se calcularán de forma proporcional al número de meses en que se cumplan de forma simultánea los requisitos previstos en el apartado 1 anterior, y tendrán como límite para cada una de las deducciones, en el caso de los contribuyentes a que se refiere el primer párrafo del apartado 1 anterior, las cotizaciones y cuotas totales a la Seguridad Social y Mutualidades devengadas en cada período impositivo. No obstante, si tuviera derecho a la deducción prevista en las letras a) o b) del apartado anterior respecto de varios ascendientes o descendientes con discapacidad, el citado límite se aplicará de forma independiente respecto de cada uno de ellos.

A efectos del cálculo de este límite se computarán las cotizaciones y cuotas por sus importes íntegros, sin tomar en consideración las bonificaciones que pudieran corresponder.

3\. Se podrá solicitar a la Agencia Estatal de Administración Tributaria el abono de las deducciones de forma anticipada. En estos supuestos, no se minorará la cuota diferencial del impuesto.

4\. Reglamentariamente se regularán el procedimiento y las condiciones para tener derecho a la práctica de estas deducciones, así como los supuestos en que se pueda solicitar de forma anticipada su abono.

Asimismo, reglamentariamente se podrán determinar los supuestos de cesión del derecho a la deducción a otro contribuyente que tenga derecho a su aplicación respecto de un mismo descendiente, ascendiente o familia numerosa.

En este caso, a efectos del cálculo de la deducción a que se refiere el apartado 2 de este artículo, se tendrá en cuenta de forma conjunta, tanto el número de meses en que se cumplan de forma simultánea los requisitos previstos en el apartado 1 de este artículo como las cotizaciones y cuotas totales a la Seguridad Social y Mutualidades correspondientes a todos los contribuyentes que tuvieran derecho a la deducción.

Se entenderá que no existe transmisión lucrativa a efectos fiscales por esta cesión.

### RIRPF, artículo 60 bis

###### Artículo 60 bis. Procedimiento para la práctica de las deducciones por familia numerosa o personas con discapacidad a cargo y su pago anticipado.

1\. Las deducciones reguladas en el artículo 81 bis de la Ley del Impuesto se aplicarán, para cada contribuyente con derecho a las mismas, proporcionalmente al número de meses en que se cumplan de forma simultánea los requisitos previstos en el apartado 1 del citado artículo, y tendrán como límite para cada deducción, las cotizaciones y cuotas a la Seguridad Social y Mutualidades de carácter alternativo devengadas en cada período impositivo con posterioridad al momento en que se cumplan tales requisitos.

No obstante, si el contribuyente tuviera derecho a la deducción prevista en las letras a) o b) del apartado 1 del artículo 81 bis de la Ley del Impuesto respecto de varios ascendientes o descendientes con discapacidad, el citado límite se aplicará de forma independiente respecto de cada uno de ellos.

En caso de familias numerosas, los incrementos de la deducción a que se refiere la letra c) del apartado 1 del artículo 81 bis de la Ley del Impuesto no se tendrá en cuenta a efectos del citado límite.

A efectos del cálculo de este límite se computarán las cotizaciones y cuotas por sus importes íntegros sin tomar en consideración las bonificaciones que pudieran corresponder.

No resultará de aplicación el citado límite cuando se trate de contribuyentes que perciban las prestaciones a que se refiere el séptimo párrafo del apartado 1 del artículo 81 bis de la Ley del Impuesto.

2\. A efectos del cómputo del número de meses para el cálculo del importe de la deducción a que se refiere el apartado anterior se tendrán en cuenta las siguientes reglas:

1.ª La determinación de la condición de familia numerosa, del estado civil del contribuyente, del número de hijos que exceda del número mínimo de hijos exigido para que la familia haya adquirido la condición de familia numerosa de categoría general o especial y de la situación de discapacidad, se realizará de acuerdo con su situación el último día de cada mes.

2.ª El requisito de alta en el régimen correspondiente de la Seguridad Social o Mutualidad se entenderá cumplido cuando esta situación se produzca en cualquier día del mes. Este requisito no será aplicable cuando se trate de contribuyentes que perciban las prestaciones a que se refiere el séptimo párrafo del apartado 1 del artículo 81 bis de la Ley del Impuesto.

3.ª Se entenderá cumplido el requisito de percibir las prestaciones a que se refiere el séptimo párrafo del apartado 1 del artículo 81 bis de la Ley del Impuesto cuando las mismas se perciban en cualquier día del mes.

La regularización del abono anticipado que ordena el RIRPF 60 bis.5.3.º:

3.º Cuando el importe de cada una de las deducciones no se correspondiera con el de su abono anticipado, los contribuyentes deberán regularizar tal situación en su declaración por este Impuesto. En el supuesto de contribuyentes no obligados a declarar, tal regularización se efectuará mediante el ingreso de las cantidades percibidas en exceso en el lugar, forma y plazo que determine la Ministra de Hacienda.

```catala-metadata
declaration scope DisabledRelativeDeduction2025:
  input relative content DisabledRelative2025
  input contributions_limit_applies content boolean
  internal requirements_met content boolean
  internal requirements_not_met content boolean
  internal computed_deduction content money
  internal limit_shortens_deduction content boolean
  output deduction content money
```

```catala
scope DisabledRelativeDeduction2025:
  # Art. 60.3 LIRPF: es persona con discapacidad quien acredita un grado igual o
  # superior al 33 por ciento, es decir, un DisabilityLevel distinto de None.
  definition requirements_met equals
    relative.disability_level != None and relative.entitled_to_family_minimum

  definition requirements_not_met equals not requirements_met

  # Art. 81 bis.1 a) y b) y 81 bis.2: hasta 1.200 euros anuales por cada
  # descendiente o ascendiente con discapacidad, proporcionales al número de meses
  # en que se cumplen los requisitos y prorrateados por partes iguales. La cuantía
  # es una sola magnitud —el importe anual prorrateado por meses y por
  # cotitulares—, así que la cadena se compone en `decimal` y se redondea una sola
  # vez al convertir los euros a `money` (`$1.00 * …`), igual que el art. 81
  # (ADR 003 §3.c.1 y §3.c.3, divergencia D-3b): la forma anterior encadenaba dos
  # divisiones sobre `money`, que redondean en cada paso.
  definition computed_deduction equals
    let amount_in_euros equals
      1200.0 * (Decimal.max of 0.0, (decimal of relative.months_meeting_requirements)) / 12.0
        / (Decimal.max of 1.0, (decimal of relative.taxpayers_sharing_deduction))
    in Money.max of $0, ($1.00 * amount_in_euros)

  # El límite del art. 81 bis.2 se compara con la cuantía ya redondeada una sola
  # vez por la definición anterior, de modo que no añade un tercer redondeo: las
  # cotizaciones son a su vez un importe legal en `money` (ADR 003 §3.c.2) y la
  # comparación es `money` con `money`, exacta (ADR 003 §3.b).
  definition limit_shortens_deduction equals
    contributions_limit_applies
    and computed_deduction > (Money.max of $0, relative.social_security_contributions)

  label disability_relative_deduction_art_81_bis_1_a_and_b
  definition deduction equals computed_deduction

  # Art. 81 bis.2 y RIRPF 60 bis.1: el límite son las cotizaciones y cuotas
  # devengadas, aplicado de forma independiente respecto de cada persona.
  label contributions_limit_art_81_bis_2
  exception disability_relative_deduction_art_81_bis_1_a_and_b
  definition deduction
  under condition limit_shortens_deduction
  consequence equals (Money.max of $0, relative.social_security_contributions)

  label requirements_not_met_art_81_bis_1_a_and_b
  exception contributions_limit_art_81_bis_2
  definition deduction
  under condition requirements_not_met
  consequence equals $0
```

```catala-metadata
declaration scope LargeFamilyDeduction2025:
  input situation content LargeFamilySituation2025
  input contributions_limit_applies content boolean
  internal requirements_met content boolean
  internal requirements_not_met content boolean
  internal proportional_base_amount content money
  internal limit_shortens_base_amount content boolean
  internal limited_base_amount content money
  internal special_category_increment content money
  internal children_exceeding_minimum_increment content money
  output deduction content money
```

```catala
scope LargeFamilyDeduction2025:
  # Art. 81 bis.1 c): ser ascendiente o hermano huérfano de padre y madre que forme
  # parte de una familia numerosa, o ascendiente separado legalmente o sin vínculo
  # matrimonial con dos hijos sin derecho a anualidades por alimentos y por los que
  # tenga derecho a la totalidad del mínimo del art. 58.
  definition requirements_met equals
    situation.large_family_member
    or situation.separated_or_unmarried_ascendant_with_two_children

  definition requirements_not_met equals not requirements_met

  # Art. 81 bis.1 c) y 81 bis.2: hasta 1.200 euros anuales por familia numerosa,
  # proporcionales a los meses en que se cumplen los requisitos y prorrateados por
  # partes iguales. La cuantía se compone en `decimal` y se redondea una sola vez
  # (ADR 003 §3.c.1 y §3.c.3, divergencia D-3b).
  definition proportional_base_amount equals
    let amount_in_euros equals
      1200.0 * (Decimal.max of 0.0, (decimal of situation.months_meeting_requirements)) / 12.0
        / (Decimal.max of 1.0, (decimal of situation.taxpayers_sharing_deduction))
    in Money.max of $0, ($1.00 * amount_in_euros)

  # La cuantía base ya está redondeada una sola vez y las cotizaciones son un
  # importe legal en `money`: el límite del art. 81 bis.2 no añade ningún
  # redondeo y la comparación es `money` con `money`, exacta (ADR 003 §3.b y
  # §3.c.2).
  definition limit_shortens_base_amount equals
    contributions_limit_applies
    and proportional_base_amount > (Money.max of $0, situation.social_security_contributions)

  label large_family_base_amount_art_81_bis_1_c
  definition limited_base_amount equals proportional_base_amount

  # Art. 81 bis.2, párrafo primero, y RIRPF 60 bis.1, párrafo tercero: los
  # incrementos de la letra c) no se tienen en cuenta a efectos del límite, de modo
  # que el límite solo recorta la cuantía base.
  label contributions_limit_art_81_bis_2
  exception large_family_base_amount_art_81_bis_1_c
  definition limited_base_amount
  under condition limit_shortens_base_amount
  consequence equals (Money.max of $0, situation.social_security_contributions)

  label special_category_increase_not_applicable_art_81_bis_1_c
  definition special_category_increment equals $0

  # Art. 81 bis.1 c), párrafo primero: «En caso de familias numerosas de categoría
  # especial, esta deducción se incrementará en un 100 por ciento». El incremento
  # es la cuantía base del art. 81 bis.1 c) —ya redondeada una sola vez— aplicada
  # al 100 %, producto exacto que no introduce ningún redondeo adicional
  # (ADR 003 §3.c.1).
  label special_category_increase_art_81_bis_1_c
  exception special_category_increase_not_applicable_art_81_bis_1_c
  definition special_category_increment
  under condition situation.special_category
  consequence equals proportional_base_amount * 100%

  # Art. 81 bis.1 c), párrafo segundo: 600 euros anuales por cada hijo que exceda
  # del número mínimo exigido para que la familia haya adquirido la condición de
  # familia numerosa de la categoría que corresponda. Como en las demás cuantías
  # del artículo, la cadena —meses, número de hijos y prorrateo— se compone en
  # `decimal` y se redondea una sola vez al pasar a `money` (ADR 003 §3.c.1 y
  # §3.c.3, divergencia D-3b).
  label children_exceeding_minimum_increase_art_81_bis_1_c
  definition children_exceeding_minimum_increment equals
    let amount_in_euros equals
      600.0 * (Decimal.max of 0.0, (decimal of situation.months_meeting_requirements)) / 12.0
        * (Decimal.max of 0.0, (decimal of situation.children_exceeding_minimum_number))
        / (Decimal.max of 1.0, (decimal of situation.taxpayers_sharing_deduction))
    in Money.max of $0, ($1.00 * amount_in_euros)

  label large_family_deduction_art_81_bis_1_c
  definition deduction equals
    limited_base_amount
    + special_category_increment
    + children_exceeding_minimum_increment

  label requirements_not_met_art_81_bis_1_c
  exception large_family_deduction_art_81_bis_1_c
  definition deduction
  under condition requirements_not_met
  consequence equals $0
```

```catala-metadata
declaration scope DisabledSpouseDeduction2025:
  input spouse content DisabledSpouse2025
  input contributions_limit_applies content boolean
  internal income_within_limit content boolean
  internal requirements_met content boolean
  internal requirements_not_met content boolean
  internal computed_deduction content money
  internal limit_shortens_deduction content boolean
  output deduction content money
```

```catala
scope DisabledSpouseDeduction2025:
  # Art. 81 bis.1 d): cónyuge no separado legalmente con discapacidad, «siempre que
  # no tenga rentas anuales, excluidas las exentas, superiores a 8.000 euros ni
  # genere el derecho a las deducciones previstas en las letras a) y b) anteriores».
  # El umbral es «superiores a 8.000 euros»: los 8.000 euros exactos deducen.
  definition income_within_limit equals
    spouse.spouse_non_exempt_annual_income <= $8,000

  definition requirements_met equals
    spouse.spouse_disability_level != None
    and not spouse.spouse_legally_separated
    and income_within_limit
    and not spouse.spouse_generates_disability_relative_deduction

  definition requirements_not_met equals not requirements_met

  # Art. 81 bis.1 d): hasta 1.200 euros anuales, proporcionales a los meses en que
  # se cumplen los requisitos y prorrateados por partes iguales. La cuantía se
  # compone en `decimal` y se redondea una sola vez (ADR 003 §3.c.1 y §3.c.3,
  # divergencia D-3b).
  definition computed_deduction equals
    let amount_in_euros equals
      1200.0 * (Decimal.max of 0.0, (decimal of spouse.months_meeting_requirements)) / 12.0
        / (Decimal.max of 1.0, (decimal of spouse.taxpayers_sharing_deduction))
    in Money.max of $0, ($1.00 * amount_in_euros)

  # La cuantía ya está redondeada una sola vez y las cotizaciones son un importe
  # legal en `money`: el límite del art. 81 bis.2 no añade ningún redondeo
  # (ADR 003 §3.b y §3.c.2).
  definition limit_shortens_deduction equals
    contributions_limit_applies
    and computed_deduction > (Money.max of $0, spouse.social_security_contributions)

  label disabled_spouse_deduction_art_81_bis_1_d
  definition deduction equals computed_deduction

  label contributions_limit_art_81_bis_2_d
  exception disabled_spouse_deduction_art_81_bis_1_d
  definition deduction
  under condition limit_shortens_deduction
  consequence equals (Money.max of $0, spouse.social_security_contributions)

  label requirements_not_met_art_81_bis_1_d
  exception contributions_limit_art_81_bis_2_d
  definition deduction
  under condition requirements_not_met
  consequence equals $0
```

```catala-metadata
declaration scope LargeFamilyAndDisabilityDeduction2025:
  input performs_registered_activity content boolean
  input receives_seventh_paragraph_benefits content boolean
  input disabled_relatives content list of DisabledRelative2025
  input large_family_situations content list of LargeFamilySituation2025
  input disabled_spouse content optional of DisabledSpouse2025
  input advance_payment_requested content boolean
  input advance_payment_received content money
  internal activity_or_benefit_requirement_met content boolean
  internal activity_or_benefit_requirement_not_met content boolean
  internal contributions_limit_applies content boolean
  output disabled_descendants_deduction content money
  output disabled_ascendants_deduction content money
  output large_family_deduction content money
  output disabled_spouse_deduction content money
  output large_family_and_disability_deduction content money
  output large_family_and_disability_deduction_against_final_tax_due content money
```

```catala
scope LargeFamilyAndDisabilityDeduction2025:
  # Art. 81 bis.1, párrafo primero, y párrafo séptimo: pueden minorar la cuota
  # diferencial los contribuyentes que realicen una actividad por la que estén dados
  # de alta en la Seguridad Social o mutualidad, así como los que perciban las
  # prestaciones que enumera el párrafo séptimo.
  label taxpayer_requirement_art_81_bis_1
  definition activity_or_benefit_requirement_met equals
    performs_registered_activity or receives_seventh_paragraph_benefits

  definition activity_or_benefit_requirement_not_met equals
    not activity_or_benefit_requirement_met

  # RIRPF 60 bis.1, párrafo último: el límite de cotizaciones no se aplica a los
  # contribuyentes que perciben esas prestaciones.
  definition contributions_limit_applies equals
    performs_registered_activity and not receives_seventh_paragraph_benefits

  # Art. 81 bis.1 a) y b). El límite se aplica de forma independiente para cada
  # persona con discapacidad, por eso cada una se calcula en su propio sub-scope.
  label disabled_descendants_deduction_art_81_bis_1_a
  definition disabled_descendants_deduction equals
    Money.sum of (map each relative among
      (list of relative among disabled_relatives such that
        relative.relative_kind = Descendant)
      to (output of DisabledRelativeDeduction2025 with {
        -- relative: relative
        -- contributions_limit_applies: contributions_limit_applies
      }).deduction)

  label disabled_ascendants_deduction_art_81_bis_1_b
  definition disabled_ascendants_deduction equals
    Money.sum of (map each relative among
      (list of relative among disabled_relatives such that
        relative.relative_kind = Ascendant)
      to (output of DisabledRelativeDeduction2025 with {
        -- relative: relative
        -- contributions_limit_applies: contributions_limit_applies
      }).deduction)

  label large_family_deduction_art_81_bis_1_c
  definition large_family_deduction equals
    Money.sum of (map each situation among large_family_situations to
      (output of LargeFamilyDeduction2025 with {
        -- situation: situation
        -- contributions_limit_applies: contributions_limit_applies
      }).deduction)

  # Art. 81 bis.1 d): la deducción por el cónyuge con discapacidad es única; si no
  # hay cónyuge en esa situación, entra Absent y la deducción es $0.
  label disabled_spouse_deduction_art_81_bis_1_d
  definition disabled_spouse_deduction equals
    match disabled_spouse with pattern
    -- Absent: $0
    -- Present content spouse:
      (output of DisabledSpouseDeduction2025 with {
        -- spouse: spouse
        -- contributions_limit_applies: contributions_limit_applies
      }).deduction

  label large_family_and_disability_deduction_art_81_bis
  definition large_family_and_disability_deduction equals
    (Money.max of $0, disabled_descendants_deduction)
    + (Money.max of $0, disabled_ascendants_deduction)
    + (Money.max of $0, large_family_deduction)
    + (Money.max of $0, disabled_spouse_deduction)

  label activity_or_benefit_requirement_not_met_art_81_bis_1
  exception large_family_and_disability_deduction_art_81_bis
  definition large_family_and_disability_deduction
  under condition activity_or_benefit_requirement_not_met
  consequence equals $0

  # Art. 81 bis.3: con abono anticipado «no se minorará la cuota diferencial del
  # impuesto»; RIRPF 60 bis.5.3.º ordena regularizar la diferencia en la declaración.
  label deduction_reduces_final_tax_due_art_81_bis_3
  definition large_family_and_disability_deduction_against_final_tax_due equals
    large_family_and_disability_deduction

  label advance_payment_regularization_art_81_bis_3
  exception deduction_reduces_final_tax_due_art_81_bis_3
  definition large_family_and_disability_deduction_against_final_tax_due
  under condition advance_payment_requested
  consequence equals
    (Money.max of $0, large_family_and_disability_deduction) - (Money.max of $0, advance_payment_received)
```

La suma por letras y el total en un solo *scope* evita repetir el prorrateo y el límite: `disabled_descendants_deduction` y `disabled_ascendants_deduction` separan las letras a) y b) porque el art. 81 bis.2 aplica el límite de forma independiente a cada persona y porque el Modelo 100 las recoge en casillas distintas. El último supuesto de la letra c) del art. 81 bis.1 —ascendiente separado legalmente o sin vínculo matrimonial— comparte cuantía con la familia numerosa y por eso es una condición más de la misma letra c), no un *scope* aparte.

## 6. Fuera de alcance

1. **La agregación de la cuota diferencial del art. 79** (§2): sus cinco letras pertenecen a `Withholdings` y a los arts. 91 y 92, y el integrador del Modelo 100 es quien suma. Los tres *scopes* de este módulo devuelven importes que minora la cuota líquida total.
2. **El abono anticipado como procedimiento:** la solicitud, su tramitación y los requisitos de cotización mensual del RIRPF 60.5 y 60 bis.3 y 4 no cambian el importe anual de la deducción. Solo se modela su consecuencia en la declaración: el art. 81.4, el art. 81 bis.3 y la regularización de los RIRPF 60.5.3.º y 60 bis.5.3.º.
3. **La cesión del derecho a la deducción** del art. 81 bis.4 y del RIRPF 60 bis.5: exige identificar a todos los contribuyentes con derecho y su acuerdo, que no son hechos de este módulo. El prorrateo por partes iguales del art. 81 bis.1, párrafo octavo, y del RIRPF 60.4 sí se modela.
4. **La pérdida del derecho a deducir** del RIRPF 59 y la devolución de lo indebidamente deducido con intereses de demora: es un procedimiento de regularización de ejercicios posteriores, no una cuantía de la cuota diferencial del ejercicio.
5. **La obligación de información del art. 81 bis.4, párrafo último,** y del RIRPF 60 bis.6: son obligaciones formales de las comunidades autónomas, del IMSERSO y de los contribuyentes, sin importe.
6. **La aplicación de la deducción cuando quien la practica es el padre o el tutor** por fallecimiento de la madre o guarda y custodia exclusiva (art. 81.1, párrafo tercero): se resuelve en quien llama al *scope*, que aporta los requisitos y los meses del contribuyente que la aplica (§4).
