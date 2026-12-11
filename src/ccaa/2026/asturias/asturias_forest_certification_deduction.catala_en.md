> Module Asturias_forest_certification_deduction
> Using Fiscal_types

# Decreto Legislativo 2/2014 (Asturias) — Artículo 14: deducción por certificación de la gestión forestal sostenible

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma
`CCAA_ASTURIAS` de `sources/MANIFEST.json`, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`, SHA-256
`7caf36926a2d1d13cb06ac72640a33dfc854814d48353e7c7771113c9daff1fe`): Decreto Legislativo 2/2014, de
22 de octubre, por el que se aprueba el texto refundido de las disposiciones legales del Principado
de Asturias en materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y la
nota de consolidación del precepto se deja como cita (`>` y `<small>`), fuera del texto articulado.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/asturias.json`, ticket
`W2-AS-17`, huella `907d5afd65829c0e055996c9f58c3fa8b242d436341c8b3ad3b9e5fd072efe89`), sin
sub-scopes. No se modifica sin pasar por el Planner.

```catala-metadata
declaration scope AsturiasForestCertificationDeduction:
  # Art. 14.1: 30 por ciento de las cantidades invertidas durante el ejercicio para la
  # obtención de la certificación de la gestión forestal sostenible de la Entidad Solicitante
  # de la Certificación Forestal Regional del Principado o entidad equivalente, por los
  # propietarios de montes ubicados en el territorio de la Comunidad. Art. 14.2: la base
  # incluye todos los costes asociados a la certificación y excluye las subvenciones
  # recibidas para ese fin. Art. 14.3: la deducción se aplica en el ejercicio en que se
  # obtenga la certificación y el importe máximo es de 1.000 euros por contribuyente.
  # Art. 14.4: prorrateo por partes iguales entre los contribuyentes con derecho en relación
  # con los mismos bienes que tributen individualmente.
  input investment_amount content money
  input public_subsidies_for_certification content money
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction_base content decimal
  internal deduction_base content decimal
  internal maximum_deduction content decimal
  internal sharing_share content decimal
  output forest_certification_deduction content money
```

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **La base del art. 14.2 es la inversión menos las subvenciones, y solo esa resta.** El llamador
   entrega en `investment_amount` las cantidades invertidas en el ejercicio «incluyendo todos los
   costes asociados al logro de la propia certificación» y en
   `public_subsidies_for_certification` las subvenciones recibidas «para ese fin», las dos ya
   delimitadas (ADR 003 §4.2). El módulo no reconstruye ninguna de las dos: resta y sigue. La resta
   se hace en `decimal` (ADR 003 §3.d.1) y el resultado se acota por abajo en cero, porque una
   deducción en cuota no puede ser negativa (ADR 003 §4.1) aunque las subvenciones superen la
   inversión.

2. **El 30 por ciento del art. 14.1 es un coeficiente `decimal`, no un importe.** Multiplica una
   sola vez la base acotada y no se convierte a `money` en ese paso (ADR 003 §3.c.1): con la base y
   el porcentaje dentro de la cadena `decimal`, la conversión al céntimo es única y final.

3. **El tope del art. 14.3 se aplica antes del prorrateo del art. 14.4, no después.** Es la lectura
   del ADR 007 §6: `maximum_deduction` es el importe máximo en `decimal` (1.000,00 euros),
   `maximum_deduction_base` es la base de inversión a la que ese máximo corresponde —el tope
   dividido por el 30 por ciento— y `deduction_base` es la base del art. 14.2 acotada por ella. Así
   cada contribuyente recibe su parte de una deducción ya acotada, que es la única forma de que la
   suma de lo deducido por todos los copropietarios no supere nunca el máximo del apartado 3 y de
   que el prorrateo del apartado 4 tenga algo que repartir.

4. **El número de contribuyentes con derecho es una precondición del llamador y el divisor se
   blinda.** El art. 14.4 reparte «por partes iguales» entre los contribuyentes con derecho sobre
   los mismos bienes que tributan individualmente; el contrato lo recibe como
   `taxpayers_sharing_deduction`, un entero mayor o igual que 1 (ADR 003 §4.4), y el módulo lo acota
   con `Integer.max of (…, 1)` para que un valor fuera de contrato no divida por cero (clase
   `zero_divisor` del ticket). `sharing_share` es la fracción `1 / n` en `decimal` y se queda dentro
   de `[0, 1]` (ADR 003 §3.e.2).

5. **Redondeo único (ADR 003 §3.d.1).** La cadena completa —resta de la base, tope y reparto— se
   arrastra en `decimal` y se convierte a `money` una única vez, en la definición de la salida. No
   hay dos productos ni dos divisiones encadenadas sobre `money`, y por eso 1.000,00 euros entre
   tres contribuyentes dan 333,33 euros y no 333,34: se redondea el cociente exacto.

6. **La salida se acota en `$0`.** `Money.max of $0, (…)` recoge la regla de las deducciones del
   ADR 003 §4.1 y protege el resultado frente a un dato fuera de dominio, sin recortar las entradas.

7. **Los hechos que el contrato no recibe los resuelve el llamador.** Que el contribuyente sea
   propietario de montes ubicados en Asturias, que la certificación la haya otorgado la Entidad
   Solicitante de la Certificación Forestal Regional del Principado o una entidad equivalente, que se
   haya obtenido en el ejercicio y que los «mismos bienes» sean un monte que constituya una finca o
   parcela independiente con referencia catastral propia —la precisión del Manual práctico de Renta
   2025 para el prorrateo— son hechos acreditados que la `catala-metadata` congelada no declara y
   que el módulo no comprueba (ADR 003 §4.2). El ejercicio en que se aplica la deducción tampoco
   entra: es el de la obtención de la certificación (art. 14.3) y llega ya resuelto.

## Artículo 14. Deducción por certificación de la gestión forestal sostenible.

###### Artículo 14. Deducción por certificación de la gestión forestal sostenible.

1\. Los contribuyentes que sean propietarios de montes ubicados en el territorio de la Comunidad Autónoma y que hayan obtenido certificación de la gestión forestal sostenible otorgada por la Entidad Solicitante de la Certificación Forestal Regional del Principado de Asturias o entidad equivalente, podrán aplicar una deducción del 30 por ciento de las cantidades invertidas durante el ejercicio para la obtención de la citada certificación.

2\. La base de la deducción la constituyen las cantidades invertidas durante el ejercicio en la obtención de la certificación de la gestión forestal sostenible, incluyendo todos los costes asociados al logro de la propia certificación y excluyendo las subvenciones que, en su caso, hubiese recibido el propietario de la finca para ese fin.

3\. La deducción se aplicará en el ejercicio en que se obtenga la certificación de la gestión forestal sostenible y el importe máximo será de 1.000 euros por contribuyente.

4\. Cuando exista más de un contribuyente con derecho a la aplicación de la deducción en relación con los mismos bienes y aquéllos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.

El 30 por ciento de la inversión neta de subvenciones, acotado en 1.000 euros por contribuyente y
repartido por partes iguales entre los copropietarios de los mismos montes (notas 1 a 6).

```catala
scope AsturiasForestCertificationDeduction:
  # Art. 14.3: «el importe máximo será de 1.000 euros por contribuyente». Es el tope de la deducción
  # en `decimal` para arrastrar la cadena sin redondear hasta el final (ADR 003 §3.d.1).
  definition maximum_deduction equals 1000.0

  # Art. 14.1 y 14.3: la base de inversión cuyo 30 por ciento agota el tope del apartado 3. El
  # decimal de Catala es exacto, de modo que acotar la base por este cociente equivale a acotar el
  # importe en 1.000 euros y deja la cadena en un solo redondeo (nota 3).
  definition maximum_deduction_base equals
    maximum_deduction / 30%

  # Art. 14.2: la base son las cantidades invertidas menos las subvenciones recibidas para la
  # certificación, en `decimal` (nota 1). Se acota por abajo en cero —una deducción en cuota no es
  # negativa (ADR 003 §4.1)— y por arriba en la base del tope del art. 14.3 (nota 3).
  definition deduction_base equals
    Decimal.min of
      (maximum_deduction_base,
       (Decimal.max of
          (0.0,
           ((decimal of investment_amount) - (decimal of public_subsidies_for_certification)))))

  # Art. 14.4: «la deducción se prorrateará por partes iguales en la declaración de cada uno de
  # ellos». La fracción se compone en `decimal` y el divisor se blinda con `Integer.max of (…, 1)`
  # frente al valor fuera de contrato 0, que no divide (clase `zero_divisor`, ADR 003 §4.4).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 14.1 a 14.4: el 30 por ciento de la base acotada, repartido entre los contribuyentes con
  # derecho. Toda la cadena va en `decimal` y hay una sola conversión a `money` (ADR 003 §3.d.1); el
  # suelo de `$0` cierra la regla de las deducciones (ADR 003 §4.1).
  definition forest_certification_deduction equals
    Money.max of $0, ($1.00 * ((deduction_base * 30%) * sharing_share))
```
