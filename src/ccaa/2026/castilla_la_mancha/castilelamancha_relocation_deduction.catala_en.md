> Module CastileLaMancha_relocation_deduction
> Using Fiscal_types

# W2-CM-11 — Deducción por traslado de vivienda habitual (art. 12 quater)

La deducción de la cuota íntegra autonómica de Castilla-La Mancha que premia el traslado de la
residencia habitual por motivos laborales a un municipio incluido en las zonas del art. 12 de la Ley
2/2021. Abona 500 euros en el período impositivo del cambio de residencia y en el siguiente, acumula
un importe por cada contribuyente que traslada la suya en tributación conjunta, exige que la base
liquidable del período en que la deducción empezó a aplicarse quede por debajo de 22.946 euros en
individual o de 31.485 en conjunta, y topa el resultado en la parte autonómica de la cuota íntegra
procedente del trabajo y de las actividades económicas. El `scope` publica el importe de la
deducción; su aplicación a la cuota líquida autonómica y la suma con el resto de deducciones de la
comunidad son del ticket de cierre.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`
(norma `CCAA_CASTILLA_LA_MANCHA` del `sources/MANIFEST.json`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`), líneas 521 a 534. Se omite la nota `<small>` de
consolidación que precede al precepto (historial de reformas), que no forma parte del texto
articulado (`sources/README.md`). El Manual práctico de Renta 2025 confirma los 500 euros, los dos
umbrales de base liquidable y la lectura del tope en declaración conjunta, y no introduce ninguna
cuantía nueva para 2026.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El traslado por motivos laborales y el municipio de destino son hechos acreditados del
   llamador.** El art. 12 quater.1 exige que el cambio de residencia se produzca «por motivos
   laborales» y que el municipio esté «de los incluidos en las zonas a que se refiere el artículo 12
   de la Ley 2/2021»; el catálogo de zonas ni siquiera está en el texto fijado. Ambos juicios entran
   ya resueltos en `relocating_taxpayers`, que cuenta solo los contribuyentes que trasladan su
   residencia en esos términos (ADR 003 §4.2): con `0` no hay supuesto de hecho y la deducción es
   0,00, sin `exception` ni condición negativa artificial que lo silencie (`AGENTS.md` §1.2).
2. **La base liquidable que se compara es la del período de la primera aplicación, no la del
   ejercicio corriente.** El apartado 1.a) habla de «la base liquidable del periodo impositivo en el
   que se hubieran comenzado a aplicar las deducciones»; el llamador entrega esa base, ya localizada
   en su período, en `general_taxable_base` y `savings_taxable_base`, y el `scope` no recibe la fecha
   del traslado y por eso no rehace la localización.
3. **La base liquidable se suma con su signo.** El art. 48.a) LIRPF permite una base liquidable
   general negativa y el ADR 003 §4.1 conserva el signo de las bases; el suelo en `$0` es de la
   deducción, que es una minoración, no de la magnitud que se compara con el umbral. La suma se hace
   en `money`, que es exacta (ADR 003 §3.b).
4. **«Inferior a» es `<` en los dos umbrales (ADR 003 §1.1).** Los 22.946 euros y los 31.485 euros
   exactos quedan fuera del derecho, y la modalidad de tributación elige el límite: individual o
   conjunta, tal como llega en `Fiscal_types.FilingMode`. La base que incumple el requisito no genera
   derecho a la deducción y el importe publicado es 0,00.
5. **La cuantía se acumula por contribuyente y el tope se aplica una sola vez sobre el total.** El
   apartado 1.c) aplica los 500 euros «por cada uno de los contribuyentes que traslade su
   residencia», mientras que el apartado 1.b) fija un tope único por el importe de la cuota íntegra
   del trabajo y de las actividades económicas; el Manual de Renta 2025 precisa que en conjunta el
   límite «es único para la declaración» aunque la deducción sea de 500 euros por contribuyente. De
   ahí que el producto se haga por el contador y el `Money.min` se aplique una sola vez, sobre el
   total acumulado, y no contribuyente a contribuyente.
6. **El tope se acota por abajo en `$0` y el contador también (ADR 003 §4.1 y §4.4).** Una cuota
   íntegra negativa es un dato fuera de dominio del llamador: la deducción en cuota nunca es
   negativa y se queda en 0,00. Un contador de contribuyentes negativo se acota con
   `Integer.max of (…, 0)` para que no reste cuantía a los que sí trasladan su residencia.
7. **Los 500 euros por contribuyente se acumulan en `money`, sin redondeo intermedio (ADR 003
   §3.b).** El importe legal tiene dos decimales y el producto por un entero es exacto, así que no
   hay cadena que arrastrar en `decimal` y el único cierre es el tope de la cuota; el suelo en `$0`
   de la deducción completa la regla de las deducciones del ADR 003 §4.1.
8. **La permanencia de cuatro años no condiciona el importe.** El apartado 1.d) exige permanecer en
   la nueva residencia el año del traslado y los tres siguientes, pero el apartado 2 no reduce la
   cuantía del ejercicio: obliga a devolver lo deducido, con intereses de demora, en el ejercicio del
   incumplimiento. Esa regularización opera sobre una liquidación ya cerrada, con unos intereses que
   este módulo no calcula, y su tipo no está fijado en `sources/`; la spec congelada no la modela y
   aquí no se condiciona el importe.
9. **El ejercicio de la deducción lo resuelve el llamador.** «En el periodo impositivo en el que se
   produzca el cambio de residencia, así como en el siguiente» son dos devengos del mismo derecho:
   quien llama entrega el contador en los dos ejercicios y no lo entrega después.

## Texto literal

### Artículo 12 quater. Deducción por traslado de vivienda habitual.

1\. El contribuyente podrá deducirse 500 euros en la cuota íntegra autonómica en el periodo impositivo en el que se produzca el cambio de residencia, así como en el siguiente, por los gastos ocasionados al trasladar la residencia habitual por motivos laborales a un municipio de Castilla-La Mancha de los incluidos en las zonas a que se refiere el artículo 12 de la Ley 2/2021, de 7 de mayo, de Medidas Económicas, Sociales y Tributarias frente a la Despoblación y para el Desarrollo del Medio Rural en Castilla-La Mancha, en las siguientes circunstancias:

a) La base liquidable del periodo impositivo en el que se hubieran comenzado a aplicar las deducciones aludidas en el punto anterior, deberá ser inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.

b) El importe de la deducción no podrá exceder de la parte autonómica de la cuota íntegra procedente de los rendimientos del trabajo y de las actividades económicas del ejercicio en que resulte aplicable la deducción.

c) En el supuesto de tributación conjunta, la deducción de 500 euros se aplicará, en cada uno de los periodos impositivos en que sea aplicable la deducción, por cada uno de los contribuyentes que traslade su residencia en los términos anteriormente comentados, con el límite de la parte autonómica de la cuota íntegra procedente de rendimientos del trabajo y de actividades económicas que corresponda a los contribuyentes que generen derecho a la aplicación de la deducción.

d) Para consolidar el derecho a la deducción, es preciso que el contribuyente permanezca en la nueva residencia habitual durante el año en que se produce el traslado y los tres siguientes.

2\. El incumplimiento de cualquiera de los dos requisitos anteriores dará lugar a la devolución de las cantidades deducidas de la cuota íntegra autonómica del ejercicio en que se produzca el incumplimiento, con los correspondientes intereses de demora.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_la_mancha.json`,
ticket `W2-CM-11`, huella `ff401a912c40e49d23fd95012568fedd8403ccea00ed5511a36b71969c1e842e`),
sin sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileLaManchaRelocationDeduction:
  # Art. 12 quater.1: 500 euros por los gastos ocasionados al trasladar la residencia habitual
  # por motivos laborales a un municipio de las zonas del art. 12 de la Ley 2/2021, en el período
  # impositivo del cambio y en el siguiente. En tributación conjunta se aplica por cada
  # contribuyente que traslade su residencia (apartado 1.c).
  input relocating_taxpayers content integer
  # Art. 12 quater.1.a): la base liquidable del período en que comenzaron a aplicarse las
  # deducciones debe ser inferior a 22.946 euros en tributación individual o a 31.485 euros en
  # tributación conjunta.
  input general_taxable_base content money
  input savings_taxable_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 12 quater.1.b) y c): el importe no puede exceder de la parte autonómica de la cuota
  # íntegra procedente de los rendimientos del trabajo y de las actividades económicas. El Manual
  # de Renta 2025 precisa que en tributación conjunta el límite es único para la declaración
  # aunque la deducción sea de 500 euros por contribuyente.
  input regional_gross_tax_on_employment_and_business_income content money
  internal combined_taxable_base content money
  internal income_limit_met content boolean
  internal gross_amount content money
  output relocation_deduction content money
```

## Implementación

```catala
scope CastileLaManchaRelocationDeduction:
  # Art. 12 quater.1.a): «La base liquidable del periodo impositivo en el que se hubieran comenzado
  # a aplicar las deducciones [...] deberá ser inferior a 22.946 euros en tributación individual o a
  # 31.485 euros en tributación conjunta». La base liquidable es la suma de la general y la del
  # ahorro (arts. 48 y 49 LIRPF) y llega ya referida al período de la primera aplicación, porque el
  # apartado 1.a) no habla del ejercicio corriente y el `scope` no recibe la fecha del traslado. La
  # suma se hace en `money`, que es exacta (ADR 003 §3.b), y se conserva el signo: el art. 48.a)
  # LIRPF admite una base general negativa y el suelo en `$0` es de la deducción, no de la base que
  # se compara con el umbral (ADR 003 §4.1).
  definition combined_taxable_base equals
    general_taxable_base + savings_taxable_base

  # Art. 12 quater.1.a): «inferior a» es `<` en los dos límites (ADR 003 §1.1), de modo que los
  # 22.946 euros y los 31.485 euros exactos quedan fuera del derecho igual que un importe superior.
  # La modalidad de tributación elige el umbral y llega como `Fiscal_types.FilingMode`.
  definition income_limit_met equals
    combined_taxable_base < (if filing_mode = Joint then $31,485 else $22,946)

  # Art. 12 quater.1 y 1.c): «500 euros [...] por cada uno de los contribuyentes que traslade su
  # residencia». ADR 003 §3.b: 500 euros es un importe legal con dos decimales y el producto por un
  # entero es exacto, así que la acumulación se hace en `money` sin redondeo intermedio.
  # ADR 003 §4.1 y §4.4: el contador se acota en 0 por abajo para que un valor fuera de dominio no
  # reste cuantía a los contribuyentes que sí trasladan su residencia.
  definition gross_amount equals
    $500.00 * (decimal of Integer.max of (relocating_taxpayers, 0))

  # Art. 12 quater.1.a): sin la base liquidable por debajo del umbral, el requisito no concurre y no
  # hay derecho a la deducción: se publica 0,00. La regla general del `scope` lleva condición
  # positiva y el requisito como guarda de la rama del derecho (AGENTS.md §1.2).
  #
  # Art. 12 quater.1.b) y 1.c): «El importe de la deducción no podrá exceder de la parte autonómica
  # de la cuota íntegra procedente de los rendimientos del trabajo y de las actividades económicas
  # del ejercicio en que resulte aplicable la deducción», y en conjunta el límite es el que
  # «corresponda a los contribuyentes que generen derecho». El Manual de Renta 2025 precisa que el
  # límite es único para la declaración, de modo que el tope se aplica una sola vez sobre el total
  # acumulado y no contribuyente a contribuyente. ADR 003 §4.1: el tope se acota por abajo en `$0`,
  # así que una cuota íntegra negativa —dato fuera de dominio del llamador— deja la deducción en
  # 0,00 y nunca la convierte en un importe a ingresar.
  definition relocation_deduction equals
    if income_limit_met then
      Money.min of
        (gross_amount,
         (Money.max of $0.00, regional_gross_tax_on_employment_and_business_income))
    else
      $0.00
```
