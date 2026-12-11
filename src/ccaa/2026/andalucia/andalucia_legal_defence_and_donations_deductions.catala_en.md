> Module Andalucia_legal_defence_and_donations_deductions
> Using Fiscal_types

# Ley 5/2021, de 20 de octubre (Andalucía) — Artículos 21, 22 y 60: deducciones por gastos de
# defensa jurídica de la relación laboral y por donativos con finalidad ecológica

Texto literal copiado sin modificar de `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`
(`BOE-A-2021-17915`, commit `feeb17585f1e3df312b83aae43ad8f81ce6f41f2`, fijado en
`sources/MANIFEST.json`): Ley 5/2021, de 20 de octubre, de Tributos Cedidos de la Comunidad Autónoma
de Andalucía. Los dos artículos que el ticket modela son dos magnitudes de la misma forma —un importe
satisfecho con un tope fijo en euros— y el art. 60, al que remiten las dos justificaciones
documentales, se transcribe al final. Se copia la redacción vigente en 2026; `sources/README.md`
confirma que el fichero está consolidado a 2026-01-01 y que la norma no contiene redacción con
efectos 1 de enero de 2027 (AGENTS.md §5.10).

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **Art. 21: la deducción es el importe satisfecho, acotado por arriba y por abajo (ADR 003 §3.b y
   §4.1).** «Por el importe que hayan satisfecho […] con el límite de 200 euros»: no hay ni un
   porcentaje ni un prorrateo, de modo que la deducción es el gasto mismo y no hay producto que
   redondear. El límite de 200 euros es un importe legal y entra en `money`, con `Money.min` sobre la
   entrada, y el resultado se acota en `$0` después, porque una deducción en cuota es una minoración y
   su importe nunca es negativo.

2. **Art. 22: el 10 por ciento se compone en `decimal` y se convierte a `money` una sola vez
   (ADR 003 §3.d.1 y AGENTS.md §5.4).** «Del 10% de las cantidades donadas durante el período
   impositivo»: el porcentaje se arrastra como fracción `10%` y la cadena `coeficiente × donación` se
   resuelve entera en `decimal`; la conversión a `money` es única, con `$1.00 * (…)`, ya en la salida.
   Encadenar el producto sobre `money` redondearía dos veces y se aparta de la cifra oficial de la
   AEAT (ADR 003 §3.d.1).

3. **El tope del art. 22.2 se aplica después de la conversión, ya en céntimos (ADR 003 §3.b y
   §3.c.2).** «El límite de deducción aplicable será de 150 euros» es un importe legal redondo, sin
   fracción de céntimo, así que la comparación en `money` es exacta y no necesita conversión: primero
   el 10 por ciento de la donación y después el límite, que es el orden que lee el precepto (apartado
   1 fija la magnitud, apartado 2 el techo).

4. **Suelo en `$0` en cada uno de los dos *scopes*, por separado (ADR 003 §4.1).** Una cantidad
   satisfecha o donada negativa —entrada fuera de dominio que el ticket declara con la clase
   `negative_money`— no puede producir una deducción negativa: el importe se acota en `$0` como último
   paso de la cadena, sin compensar con nada.

5. **La calificación de la entidad y la efectividad de la donación son hechos del llamador (art. 22.1
   y 22.3, ADR 003 §4.2 y §4.4).** El apartado 1 solo alcanza a las entidades públicas dependientes de
   la Comunidad Autónoma de Andalucía o de corporaciones locales andaluzas cuya finalidad sea la
   defensa y conservación del medio ambiente y recursos afectos a programas de esa naturaleza, y a las
   entidades sin fines lucrativos y beneficiarias del mecenazgo de los arts. 2 y 16 de la Ley 49/2002
   «siempre que su fin exclusivo sea la defensa del medio ambiente y se hallen inscritas» en los
   registros andaluces; el apartado 3 remite la efectividad de la donación al art. 24 de la Ley
   49/2002. Ninguna de esas condiciones viaja en el contrato congelado, que solo recibe el importe
   donado: el llamador aporta en `ecological_donations_amount` las cantidades que **ya** cumplen el
   supuesto, y el módulo no las recalifica ni las reparte.

6. **El gasto de defensa jurídica llega calificado por el llamador (art. 21.1, ADR 003 §4.2).** El
   precepto alcanza al importe satisfecho «en concepto de gastos de defensa jurídica derivados de la
   relación laboral en procedimientos judiciales de despido, extinción de contrato y reclamación de
   cantidades». El contrato no recibe el tipo de procedimiento ni la naturaleza del gasto, así que
   `legal_defence_expenses` es el importe que ya corresponde a ese supuesto; el módulo solo lo acota.

7. **La justificación documental de los arts. 21.2 y 22.3 no se modela (art. 60).** El art. 60 obliga a
   conservar los justificantes durante el plazo máximo de prescripción y habilita a la Consejería
   competente en materia de Hacienda para establecer obligaciones específicas de justificación por
   orden. Es un deber de acreditación, no una magnitud de la deducción, y ningún precepto fijado
   convierte la tenencia del justificante en un requisito cuyo incumplimiento reduzca el importe; los
   dos derechos entran como hechos del llamador.

8. **Ningún artículo condiciona el derecho a un hecho booleano, así que no hay `label` ni
   `exception` (AGENTS.md §1.2).** Los dos *scopes* tienen una regla única y positiva: no hay una
   condición negativa que silenciar y el módulo no inventa un `Conflict` para el que la ley no da
   supuesto de exclusión.

9. **Sin reparto entre declarantes ni incompatibilidades.** Ninguno de los dos artículos prorratea la
   deducción entre cónyuges ni la declara incompatible con otra; el tope es de quien satisface el gasto
   o realiza la donación. La aplicación a la cuota líquida autonómica, la suma con las demás
   deducciones y su límite son del ticket de cierre `W2-AN-12` (`Andalucia_tax_liability`) y no de este
   módulo.

## Los `scopes` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/andalucia.json`, ticket
`W2-AN-10`, huella `27cf1848d071a7836269292e9c3912278962162e3e0faa408473adaf7cb226f8`). No se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope AndaluciaLegalDefenceExpensesDeduction:
  # Art. 21.1: importe satisfecho en concepto de gastos de defensa jurídica derivados de
  # la relación laboral en procedimientos judiciales de despido, extinción de contrato y
  # reclamación de cantidades, con el límite de 200 euros.
  input legal_defence_expenses content money
  internal maximum_deduction content money
  output legal_defence_expenses_deduction content money

declaration scope AndaluciaEcologicalDonationsDeduction:
  # Art. 22.1: 10 % de las cantidades donadas en el período a las entidades públicas
  # dependientes de la Comunidad Autónoma de Andalucía o de corporaciones locales
  # andaluzas y a las entidades sin fines lucrativos y beneficiarias del mecenazgo cuya
  # finalidad exclusiva sea la defensa del medio ambiente.
  input ecological_donations_amount content money
  # Art. 22.2: el límite de deducción aplicable será de 150 euros.
  internal coefficient content decimal
  internal maximum_deduction content money
  output ecological_donations_deduction content money
```

## Artículo 21. Deducción autonómica por gastos de defensa jurídica de la relación laboral.

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas por el importe que hayan satisfecho, en concepto de gastos de defensa jurídica derivados de la relación laboral en procedimientos judiciales de despido, extinción de contrato y reclamación de cantidades, con el límite de 200 euros.

2\. El derecho a disfrutar de la deducción se justificará de acuerdo con lo previsto en el artículo 60.

## Artículo 22. Deducción autonómica por donativos con finalidad ecológica.

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas del 10% de las cantidades donadas durante el período impositivo a favor de cualquiera de las siguientes instituciones:

a) Las entidades públicas dependientes de la Comunidad Autónoma de Andalucía o de corporaciones locales de Andalucía, cuya finalidad sea la defensa y conservación del medio ambiente, quedando afectos dichos recursos al desarrollo de programas de esta naturaleza.

b) Las entidades sin fines lucrativos y las entidades beneficiarias del mecenazgo, reguladas respectivamente en los artículos 2 y 16 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de incentivos fiscales al mecenazgo, siempre que su fin exclusivo sea la defensa del medio ambiente y se hallen inscritas en los correspondientes registros de la Comunidad Autónoma de Andalucía.

2\. El límite de deducción aplicable será de 150 euros.

3\. La efectividad de la donación prevista en este artículo se justificará de conformidad con lo previsto en el artículo 24 de la Ley 49/2002, de 23 de diciembre, y en sus normas de desarrollo.

## El cálculo

El art. 21 no tiene producto: el gasto entra y sale acotado en su límite legal y en `$0` (nota 1). El
art. 22 compone el 10 por ciento en `decimal`, lo convierte a `money` una sola vez y acota el resultado
en 150 euros y en `$0` (notas 2, 3 y 4). Ninguno de los dos tiene condición booleana que modelar
(nota 8).

```catala
scope AndaluciaLegalDefenceExpensesDeduction:
  # Art. 21.1: «con el límite de 200 euros». El límite es un importe legal en `money`, con dos
  # decimales y sin fracción de céntimo (ADR 003 §3.b).
  definition maximum_deduction equals $200.00

  # Art. 21.1: la deducción es «el importe que hayan satisfecho» acotado por arriba en el límite del
  # artículo y por abajo en `$0`: una deducción en cuota es una minoración y su importe nunca es
  # negativo (nota 4 y ADR 003 §4.1). No hay producto ni división, así que no hay nada que redondear
  # (nota 1).
  definition legal_defence_expenses_deduction equals
    Money.max of $0, (Money.min of legal_defence_expenses, maximum_deduction)

scope AndaluciaEcologicalDonationsDeduction:
  # Art. 22.1: «del 10% de las cantidades donadas durante el período impositivo». El tipo entra como
  # fracción (`10%` = 0,10) y se arrastra en `decimal` (ADR 003 §3.e.2).
  definition coefficient equals 10%

  # Art. 22.2: «El límite de deducción aplicable será de 150 euros».
  definition maximum_deduction equals $150.00

  # Art. 22.1 y 22.2: el 10 por ciento se compone en `decimal` sobre la donación y se convierte a
  # `money` una sola vez con `$1.00 * (…)` (nota 2, AGENTS.md §5.4 y ADR 003 §3.c.1 y §3.d.1); el
  # importe ya en céntimos se acota en el límite de 150 euros del apartado 2 y en `$0`, que es el
  # orden del precepto y el suelo de toda deducción (notas 3 y 4, ADR 003 §3.b y §4.1).
  definition ecological_donations_deduction equals
    Money.max of $0, (Money.min of ($1.00 * (coefficient * (decimal of ecological_donations_amount))), maximum_deduction)
```

## Artículo 60. Obligaciones formales.

1\. Los contribuyentes del impuesto sobre la renta de las personas físicas estarán obligados a conservar durante el plazo máximo de prescripción los justificantes y documentos que acrediten el derecho a disfrutar de las deducciones de la cuota íntegra autonómica que se contemplan en la presente Ley y que hayan aplicado en sus declaraciones por dicho impuesto.

2\. Mediante orden del titular de la Consejería competente en materia de Hacienda podrán establecerse obligaciones específicas de justificación, destinadas al control de las deducciones a que se refiere el apartado anterior.

El artículo no fija ningún importe ni condición cuyo incumplimiento reduzca las deducciones de los
arts. 21 y 22 a las que remiten sus apartados 2 y 3: impone conservar los justificantes y habilita a
la Consejería para desarrollar la justificación por orden. Por eso no tiene *scope* propio y la
acreditación documental entra como hecho del llamador, en los términos de la decisión 7.
