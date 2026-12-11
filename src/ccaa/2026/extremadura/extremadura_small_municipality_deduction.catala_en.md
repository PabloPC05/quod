> Module Extremadura_small_municipality_deduction
> Using Fiscal_types

# Ley 6/2010 (Extremadura) — Artículos 11 ter y 12 bis. Deducción por residir en municipios y entidades locales menores de menos de 3.000 habitantes

La deducción de la cuota íntegra autonómica extremeña por residencia habitual en municipios y
entidades locales menores con población inferior a 3.000 habitantes (art. 11 ter de la Ley 6/2010,
en la redacción del Decreto Legislativo 1/2021 y de la Ley 2/2026) y la exclusión de los límites de
renta que el art. 12 bis concede a esos mismos contribuyentes cuando son familia numerosa o
ascendiente con dos hijos.

Texto literal copiado sin modificar de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (norma
del `sources/MANIFEST.json` en el commit `63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), líneas 511 a
524 para el art. 11 ter y 705 a 721 para el art. 12 bis. Los dos preceptos llevan notas `<small>` de
consolidación —cinco en el art. 11 ter (Ley 2/2026, de 3 de agosto, y Ley 3/2022, de 17 de marzo) y
cinco en el art. 12 bis (leyes 2/2026, 1/2024 y 3/2022)—, que se excluyen como notas conforme a
`sources/README.md`: el cuerpo transcrito es el vigente en 2026 y las notas solo fechan la
modificación. El fichero fijado no contiene redacción autonómica con efectos 1 de enero de 2027 para
estos dos artículos (`AGENTS.md` §5.10).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **La deducción es el 15 % de la cuota íntegra autonómica, no de una base de gasto.** El art.
   11 ter.1 dice «podrán deducirse de la cuota íntegra autonómica el 15% de su importe»: el
   porcentaje recae sobre la cuota íntegra autonómica del art. 73 LIRPF, que entra como
   `regional_gross_tax`, y no sobre una base de cantidades satisfechas. Es una de las deducciones
   que el art. 77.1.b) LIRPF resta de la cuota íntegra autonómica, antes de la cuota líquida.
2. **«Inferior a 3.000 habitantes» es `< 3000`** (ADR 003 §1.1: «inferior a» no admite el valor
   exacto). Con 3.000 habitantes de derecho el contribuyente no tiene derecho a la deducción ni a la
   exclusión del art. 12 bis. La población es un dato del llamador —población de derecho del padrón
   del municipio o entidad local menor de residencia habitual— que el *scope* no reconstruye
   (ADR 003 §4.4).
3. **«No superen» es `<=`** (ADR 003 §1.1): 30.000,00 euros en tributación individual y 55.000,00 en
   conjunta se quedan dentro del límite y 30.000,01 o 55.000,01 fuera. La suma es la de las bases
   imponibles general (art. 48 LIRPF) y del ahorro (art. 49 LIRPF), que entran como dos `money`
   separados; una base general negativa se conserva con su signo (ADR 003 §4.1) y por tanto cumple
   el límite con holgura, sin que el *scope* la recorte a cero.
4. **El art. 12 bis suspende el límite de renta, no el requisito de población ni el porcentaje.** La
   exclusión se modela como una condición interna más (`article_12_bis_applies`) que se suma en
   disyuntiva al límite del art. 11 ter.2, y exige a la vez la residencia en municipio de menos de
   3.000 habitantes y uno de los dos supuestos de las letras a) y b): título de familia numerosa
   (Ley 40/2003) o ascendiente separado legalmente o sin vínculo matrimonial con dos hijos en las
   condiciones del art. 58 LIRPF. Los dos supuestos son alternativos —el artículo los enumera con
   «o»— y entran como hechos acreditados del llamador (ADR 003 §4.2 y §4.4): el *scope* no
   reconstruye el título de familia numerosa ni el mínimo por descendientes.
5. **En tributación conjunta el porcentaje recae sobre la parte de cuota del contribuyente.** El
   art. 11 ter no desarrolla el reparto; el Manual práctico de Renta 2025 lo publica: cuota íntegra
   autonómica × (base liquidable total del contribuyente ÷ suma de las bases liquidables totales de
   los contribuyentes de la unidad familiar). Ese reparto es `attribution_share`, una fracción en
   `[0, 1]` (ADR 003 §3.e.2): en tributación individual vale la unidad y en conjunta es el cociente
   acotado por arriba en 1 y por abajo en 0, para que una base del contribuyente mayor que la de su
   unidad —dato fuera de contrato— no multiplique la cuota. El cociente se arrastra exacto en
   `decimal` y no se redondea: es un coeficiente de reparto interno, no un tipo con dos decimales
   (ADR 003 §3.d.3).
6. **El divisor se blinda antes de dividir** (clase `zero_divisor` del ticket): el denominador es
   `family_unit_total_taxable_bases`, que el llamador entrega positivo y no menor que la base del
   contribuyente, y el *scope* lo acota con `Decimal.max of …, 1.0` para que un valor nulo o negativo
   no llegue nunca al cociente (ADR 003 §4.5). Un dato así es un error de quien llama, no un supuesto
   regulado, y el *scope* no inventa un reparto distinto del que la norma describe.
7. **Redondeo único (ADR 003 §3.d.1 y `AGENTS.md` §5.4).** Toda la cadena —coeficiente del 15 %,
   importe de la cuota y fracción de atribución— se compone en `decimal` y se convierte a `money` una
   sola vez con `$1.00 * (…)`. El resultado se acota después en `$0` porque la deducción minora una
   cuota y no puede ser negativa (ADR 003 §4.1): una cuota íntegra autonómica negativa —supuesto de
   bases negativas— no genera una deducción de signo contrario.
8. **Ninguna condición negativa (`AGENTS.md` §1.2).** Sin residencia en municipio de menos de 3.000
   habitantes, o sin base imponible dentro del límite y sin el supuesto del art. 12 bis, no hay
   deducción: es la regla general del *scope*, y el derecho entra como `exception` de ella con la
   condición positiva completa. No hay dos supuestos que puedan concurrir sobre la misma salida, así
   que no hace falta ningún `not` ni encadenar excepciones hermanas.

## La `catala-metadata` congelada por el Planner

Es la de `docs/wave2_backlog/extremadura.json`, ticket `W2-EX-10`, huella
`93445f641bd28e98bb4a86b5c7833734629bdc38782ffb5eb3e0763a427b44c6`, reproducida aquí completa y sin
cambios. No se modifica sin pasar por el Planner (`AGENTS.md` §5.1 y §5.8).

```catala-metadata
declaration scope ExtremaduraSmallMunicipalityResidenceDeduction:
  # Art. 11 ter.1: 15 % de la cuota íntegra autonómica para los contribuyentes con residencia
  # habitual en municipios y entidades locales menores con población inferior a 3.000 habitantes.
  input regional_gross_tax content money
  # Art. 11 ter, «Particularidades en caso de tributación conjunta» (Manual práctico de Renta
  # 2025): el porcentaje se aplica sobre la parte de la cuota íntegra autonómica que corresponda
  # al contribuyente, proporcional a su base liquidable total.
  input filing_mode content Fiscal_types.FilingMode
  input contributor_total_taxable_base content money
  input family_unit_total_taxable_bases content money
  # Art. 11 ter.2 y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  internal article_12_bis_applies content boolean
  internal attribution_share content decimal
  internal income_limit_met content boolean
  internal coefficient content decimal
  output small_municipality_residence_deduction content money
```

## Artículo 11 ter. Deducción en la cuota íntegra autonómica para los contribuyentes con residencia habitual en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes.

1\. Los contribuyentes con residencia habitual en Extremadura podrán deducirse de la cuota íntegra autonómica el 15% de su importe si residen en municipios y entidades locales menores con población inferior a 3.000 habitantes.

2\. Tendrán derecho a la aplicación de esta deducción los contribuyentes cuyas sumas de la base imponible general y del ahorro no superen los 30.000 euros en tributación individual y 55.000 euros en tributación conjunta.

El apartado 1 fija el porcentaje y el requisito de residencia, y el apartado 2 el límite de la suma de
las bases imponibles con sus dos umbrales, uno por modalidad de tributación. El apartado 2 es el que
la Ley 2/2026, de 3 de agosto, elevó a 55.000 euros en conjunta, con efectos desde el 1 de enero de
2026 según su disposición final 7 (nota de consolidación que se excluye). No hay un importe máximo de
deducción en euros: el único techo es la propia cuota íntegra autonómica sobre la que se aplica el
porcentaje.

## Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

El artículo exime de todo límite de bases imponibles a las deducciones que enumera —entre ellas la del
art. 11 ter— cuando el contribuyente reside en un municipio o entidad local menor de menos de 3.000
habitantes **y además** es familia numerosa (letra a) o ascendiente separado o sin vínculo matrimonial
con dos hijos en las condiciones del art. 58 LIRPF (letra b). Las dos condiciones son acumulativas con
la de población: la exclusión no alcanza a quien, residiendo en un municipio mayor, sea familia
numerosa. La letra b) se recibe como un hecho acreditado del llamador (`single_parent_with_two_children`),
que ya ha comprobado la ausencia de anualidades por alimentos y la titularidad de la totalidad del
mínimo por descendientes (ADR 003 §4.2 y §4.4).

```catala
scope ExtremaduraSmallMunicipalityResidenceDeduction:
  # Art. 11 ter.1: «podrán deducirse de la cuota íntegra autonómica el 15% de su importe». El
  # porcentaje se aplica a la cuota íntegra autonómica del art. 73 LIRPF (nota 1).
  definition coefficient equals 15%

  # Art. 11 ter.2: «cuyas sumas de la base imponible general y del ahorro no superen los 30.000
  # euros en tributación individual y 55.000 euros en tributación conjunta». «No superen» es `<=`
  # (ADR 003 §1.1): el valor exacto queda dentro. Una base imponible general negativa se conserva
  # con su signo (arts. 48 y 50.3 LIRPF, ADR 003 §4.1) y por tanto cumple el límite.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $30,000.00
    else (general_tax_base + savings_tax_base) <= $55,000.00

  # Art. 12 bis: «no existirá ningún límite en las bases imponibles general y del ahorro siempre que
  # se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con
  # una población inferior a 3.000 habitantes y además: a) formen parte de una familia que tenga la
  # consideración legal de numerosa, o b) sean ascendientes separado legalmente, o sin vínculo
  # matrimonial, con dos hijos …». La población es acumulativa con las dos letras, que son
  # alternativas entre sí (notas 2 y 4).
  definition article_12_bis_applies equals
    municipality_population < 3000
    and (large_family_title or single_parent_with_two_children)

  # Art. 11 ter, «Particularidades en caso de tributación conjunta» del Manual práctico de Renta
  # 2025: la parte de cuota del contribuyente es proporcional a su base liquidable total dentro de la
  # suma de las bases liquidables totales de la unidad familiar. La fracción se acota en `[0, 1]`
  # (ADR 003 §3.e.2) y se arrastra exacta en `decimal` porque es un coeficiente de reparto interno
  # (ADR 003 §3.d.3). En tributación individual vale la unidad. El divisor se blinda con
  # `Decimal.max of …, 1.0` para que un dato fuera de contrato —base de la unidad nula o
  # negativa— no llegue nunca al cociente (ADR 003 §4.5; clase `zero_divisor` del ticket).
  definition attribution_share equals
    if filing_mode = Individual
    then 1.0
    else Decimal.max of 0.0,
      (Decimal.min of 1.0,
        (decimal of contributor_total_taxable_base
         / Decimal.max of (decimal of family_unit_total_taxable_bases), 1.0))

  # Art. 11 ter.1 y 12 bis: sin residencia en municipio o entidad local menor de menos de 3.000
  # habitantes, o sin base imponible dentro del límite del apartado 2 y sin el supuesto del art. 12
  # bis, no hay deducción. Es la regla general del *scope* (nota 8).
  label no_right_to_small_municipality_residence_deduction_art_11_ter
  definition small_municipality_residence_deduction equals $0

  # Art. 11 ter.1 y 2 y art. 12 bis: el derecho exige la residencia en el municipio de menos de 3.000
  # habitantes y, además, o la suma de las bases dentro de su límite o el supuesto de exclusión del
  # art. 12 bis. La cadena entera —coeficiente, cuota y fracción de atribución— se compone en
  # `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1); el importe se acota después en
  # `$0` porque ninguna deducción en cuota puede ser negativa (ADR 003 §4.1).
  label small_municipality_residence_deduction_art_11_ter
  exception no_right_to_small_municipality_residence_deduction_art_11_ter
  definition small_municipality_residence_deduction
  under condition
    municipality_population < 3000
    and (income_limit_met or article_12_bis_applies)
  consequence equals
    Money.max of $0,
      ($1.00
       * (coefficient
          * decimal of regional_gross_tax
          * attribution_share))
```
