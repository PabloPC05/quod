# ADR-067: Alcance de las interfaces congeladas de límites IP e ITSGF — W5

- **Fecha:** 2026-12-23
- **Estado:** Correcciones de alcance y criterio de cálculo documentadas para el Blind Auditor L117
- **Ámbito:** W5-IP-16 a W5-IP-19, W5-IP-22 y W5-IP-24 (IP e ITSGF).
- **Contrato congelado:** `docs/wave5_backlog/ip_itsgf.json`; se conservan sin cambios las huellas SHA-256 `7707633a33d591fee75ddaa3a1281ba1625e4861ffadfe169eb3422a1e456585` (W5-IP-18), `f5afabd8fd73672405c9971d14984178beb804e48d71e9b35d7aac0a8099092a` (W5-IP-19) y `c7b8426bd27fa330a90a291fddaa70c49fa66f6e7f5c392c3196df492c2b1eec` (W5-IP-24).

## Texto legal fijado

**LIP, artículo 32.1 (W5-IP-18 y por remisión W5-IP-24):** «En el caso de obligación personal de contribuir y sin perjuicio de lo que se disponga en los Tratados o Convenios Internacionales, de la cuota de este Impuesto se deducirá [...] la cantidad menor de las dos siguientes».

**LIP, artículo 32.2 (W5-IP-18 y por remisión W5-IP-24):** «Se entenderá por tipo medio efectivo de gravamen, el resultado de multiplicar por 100 el cociente obtenido de dividir la cuota íntegra resultante de la aplicación de la escala por la base liquidable. El tipo medio efectivo de gravamen se expresará con dos decimales».


Las citas siguientes se copian literalmente de `sources/ip_19_1991/2026/BOE-A-1991-14392.md` y `sources/ip_19_1991/2026/BOE-A-2022-22684.md`.

**LIP, artículo 31.uno (W5-IP-19):**

> Uno. La cuota íntegra de este Impuesto conjuntamente con las cuotas del Impuesto sobre la Renta de las Personas Físicas, no podrá exceder, para los sujetos pasivos sometidos al impuesto por obligación personal, del 60 por 100 de la suma de las bases imponibles de este último. A estos efectos:
>
> Se sumará a la base imponible del ahorro el importe de los dividendos y participaciones en beneficios a los que se refiere la letra a) del apartado 6 de la disposición transitoria vigésima segunda del texto refundido de la Ley del Impuesto sobre Sociedades aprobado por el Real Decreto Legislativo 4/2004, de 5 de marzo.

**LIP, artículo 32.1 (W5-IP-18 y por remisión W5-IP-24):**

> 1\. En el caso de obligación personal de contribuir y sin perjuicio de lo que se disponga en los Tratados o Convenios Internacionales, de la cuota de este Impuesto se deducirá, por razón de bienes que radiquen y derechos que pudieran ejercitarse o hubieran de cumplirse fuera de España, la cantidad menor de las dos siguientes:

**LIP, artículo 33.uno (W5-IP-18 y por remisión W5-IP-24):**

> La anterior bonificación no será de aplicación a los no residentes en dichas ciudades, salvo por lo que se refiera a valores representativos del capital social de entidades jurídicas domiciliadas y con objeto social en las citadas ciudades o cuando se trate de establecimientos permanentes situados en las mismas.

**L38/2022, artículo 3.Doce.1, 3.Trece y 3.Catorce (W5-IP-24):**

> 1\. La cuota íntegra de este impuesto, conjuntamente con las cuotas del Impuesto sobre la Renta de las Personas Físicas y del Impuesto sobre el Patrimonio, no podrá exceder, para los sujetos pasivos sometidos al impuesto por obligación personal, del 60 por 100 de la suma de las bases imponibles del primero.
>
> Trece. Impuestos satisfechos en el extranjero. En el caso de obligación personal de contribuir y sin perjuicio de lo que se disponga en los Tratados o Convenios Internacionales, resultará aplicable en este impuesto la deducción por impuestos satisfechos en el extranjero en los términos establecidos en la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.
>
> Catorce. Bonificación de la cuota en Ceuta y Melilla. Si entre los bienes o derechos de contenido económico computados para la determinación de la base imponible figurase alguno situado o que debiera ejercitarse o cumplirse en Ceuta y Melilla y sus dependencias, a la parte de la cuota que proporcionalmente corresponda a los mencionados bienes o derechos le resultará aplicable la bonificación de la cuota en Ceuta y Melilla regulada en la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

## Decisiones de alcance y precondiciones del llamador

Las firmas y las huellas SHA-256 congeladas se conservan. Los hechos que faltan en una firma son precondiciones explícitas del llamador; cada scope calcula únicamente con las magnitudes que su contrato sí recibe.

1. **W5-IP-16, obligación personal de no residente (LIP art. 28).** `IpExemptMinimum` recibe `taxes_under_real_obligation`, pero no residencia ni el subtipo no residente por obligación personal. El llamador selecciona `regional_minimum_approved = false` para la obligación real y para el no residente por obligación personal a quien el art. 28.tres extiende el mínimo estatal de 700.000 euros; para el resto de sujetos por obligación personal transmite la aprobación y cuantía autonómicas aplicables. `IpLiquidableBase` recibe el mínimo ya resuelto. Ninguna residencia se deduce de la base ni de otro importe.
2. **W5-IP-17, obligación personal de no residente (LIP art. 30.3).** `IpStateScale` recibe obligación real, pero no residencia/no residencia por obligación personal. El llamador pone `regional_scale_approved = false` para esos dos supuestos, porque la ley manda la escala estatal del art. 30.2; solo pasa la escala autonómica aprobada a los demás sujetos por obligación personal. `IpGrossTax` aplica la escala que recibe.
3. **W5-IP-18, obligación personal y convenio (LIP art. 32.1).** `IpForeignTaxDeduction` solo expresa el cálculo doméstico de la cantidad menor de las letras a) y b); el llamador solo lo invoca dentro de obligación personal y aporta `foreign_tax_paid`, `liquidable_base` y `foreign_taxed_liquidable_base` ya resueltos conforme al convenio que corresponda. La frase legal literal «sin perjuicio de lo que se disponga en los Tratados o Convenios Internacionales» exige aplicar el convenio; la firma congelada no aporta su regla ni su importe. Por ello `international_treaty_provides_otherwise` no anula la deducción ni modela por sí solo el convenio. La entrada es una precondición/documentación del caso y la cuota convencional efectiva queda resuelta por el llamador.
4. **W5-IP-19, obligación personal y dividendos (LIP art. 31.uno).** `IpIrpfJointLimit` se invoca solo para sujetos pasivos por obligación personal. El llamador incorpora a `irpf_savings_taxable_base` el importe de los dividendos y participaciones en beneficios que el art. 31.uno manda sumar, antes de excluir la parte de ganancias patrimoniales a largo plazo. La spec congelada no proporciona una entrada separada para esos dividendos.
5. **W5-IP-24, obligación personal, dividendos y convenio.** `ItsgfJointLimit` se invoca solo para sujetos por obligación personal; el llamador incluye en `irpf_savings_taxable_base` los dividendos y participaciones que el art. 31.uno incorpora por remisión, antes de excluir las ganancias patrimoniales a largo plazo. `ItsgfForeignTaxDeduction` solo calcula la regla doméstica del art. 32 LIP remitida por el art. 3.Trece L38/2022: el llamador resuelve previamente obligación personal y convenio y suministra los importes/base resultantes. `ItsgfCeutaMelillaBonus` calcula el prorrateo y el 75 % del art. 33 LIP; el llamador solo lo invoca cuando se cumplen las condiciones de residencia o excepción del art. 33.uno. Las firmas congeladas no reciben esos hechos de residencia, obligación o convenio.
6. **W5-IP-22, suelo de base ITSGF.** El art. 3.Ocho.1 L38/2022 define la base imponible por el valor del patrimonio neto y el apartado 2 calcula ese patrimonio por diferencia. La base imponible atribuida no baja de cero: se mantiene `net_wealth` como magnitud neta informativa, y `taxable_base` aplica el suelo de `$0` con `label`/`exception`, conforme a ADR 003 §4.1. El llamador entrega una participación atribuida válida.
7. **Tipo medio extranjero del IP e ITSGF.** El texto literal del art. 32.2 LIP exige porcentaje a dos decimales. ADR 003 §3.e.1 dispone redondear los porcentajes expresados con dos decimales salvo evidencia oficial de truncamiento; no se ha hallado tal excepción para el art. 32.2. Se redondea el porcentaje antes de aplicarlo y el producto con la base extranjera se conserva en `decimal` hasta una única conversión final a `money`, conforme a §3.c.1. En consecuencia, `effective_average_rate` se expresa en porcentaje (0–100), también en `ItsgfForeignTaxDeduction`.

Estas precondiciones delimitan el modelo parcial sin inventar entradas ni inferir hechos legales de importes. Si un llamador no puede satisfacerlas con evidencia, no debe invocar el scope como resultado completo del supuesto.

## Corrección que sí cabe en el contrato

El hallazgo de prorrateo familiar de W5-IP-24 sí se resuelve sin tocar metadata. El scope recibe la cuota individual, la lista de cuotas ITSGF familiares y el indicador de tributación conjunta. La reducción primero se limita al exceso familiar o al 80 % de la cuota agregada, y después se prorratea según la cuota individual sobre la familiar. La conversión final a `money` se hace una sola vez. Se añadió una regresión con una reducción familiar de 70.000 euros, un tope familiar de 80.000 euros y una cuota individual de 50.000 euros: la reducción individual es 35.000 euros.
