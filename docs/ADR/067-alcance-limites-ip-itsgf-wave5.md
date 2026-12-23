# ADR-067: Alcance de las interfaces congeladas de límites IP e ITSGF — W5

- **Fecha:** 2026-12-23
- **Estado:** Pendiente de decisión del Blind Auditor L99
- **Ámbito:** W5-IP-18 (`IpForeignTaxDeduction`), W5-IP-19 (`IpIrpfJointLimit`) y W5-IP-24 (`ItsgfJointLimit`, `ItsgfForeignTaxDeduction`, `ItsgfCeutaMelillaBonus`).
- **Contrato congelado:** `docs/wave5_backlog/ip_itsgf.json`; se conservan sin cambios las huellas SHA-256 `7707633a33d591fee75ddaa3a1281ba1625e4861ffadfe169eb3422a1e456585` (W5-IP-18), `f5afabd8fd73672405c9971d14984178beb804e48d71e9b35d7aac0a8099092a` (W5-IP-19) y `c7b8426bd27fa330a90a291fddaa70c49fa66f6e7f5c392c3196df492c2b1eec` (W5-IP-24).

## Texto legal fijado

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

## Decisión y límites de la interfaz

No se añaden entradas ni se cambia la `catala-metadata`: el Planner congeló los contratos y los tres hashes anteriores deben permanecer idénticos. Los hallazgos que requieren hechos ausentes quedan expuestos como limitaciones de alcance para la decisión vinculante del Blind Auditor:

1. **W5-IP-18, obligación personal y tratado.** `IpForeignTaxDeduction` no recibe el tipo de obligación personal. Su booleano `international_treaty_provides_otherwise` solo distingue que existe una regla convencional; no recibe el importe alternativo del tratado. Por tanto, ni es posible condicionar la deducción al tipo de obligación ni calcular el efecto convencional desde esta interfaz. Forzar cero cuando el booleano es verdadero no está sustentado por el texto legal; el caso requiere una spec que modele el resultado convencional antes de aplicar la deducción.
2. **W5-IP-19, obligación personal.** `IpIrpfJointLimit` no recibe el tipo de obligación personal. No puede limitar la aplicación del art. 31.uno a los sujetos pasivos sometidos por obligación personal.
3. **W5-IP-19, dividendos.** `IpIrpfJointLimit` no recibe el importe de los dividendos y participaciones citado por el art. 31.uno.a). El llamador no puede representar explícitamente ese componente ni sumarlo a la base del ahorro con las entradas congeladas actuales.
4. **W5-IP-24, obligación personal.** `ItsgfJointLimit` carece de una entrada para el tipo de obligación personal, así que no puede restringir el límite del art. 3.Doce.1 a ese supuesto legal.
5. **W5-IP-24, dividendos.** `ItsgfJointLimit` no tiene entrada para los dividendos y participaciones que el art. 31.uno.a) incorpora por remisión. No puede completar la base imponible del ahorro con ese componente.
6. **W5-IP-24, deducción extranjera y bonificación de Ceuta/Melilla.** `ItsgfForeignTaxDeduction` no recibe el tipo de obligación personal, una condición de tratado ni el resultado alternativo que disponga el tratado. `ItsgfCeutaMelillaBonus` no recibe residencia en la ciudad, participaciones de entidades domiciliadas y con objeto social allí, ni establecimientos permanentes en la ciudad. Sus entradas congeladas no permiten expresar los ámbitos y salvedades de los arts. 3.Trece y 3.Catorce L38/2022 por remisión a los arts. 32.1 y 33.uno LIP.

Estas carencias no se sustituyen con condiciones artificiales ni con supuestos inferidos de otros importes. La resolución de cada punto requiere una nueva congelación del Planner con las entradas legales necesarias y sus casos de frontera. Hasta entonces, el auditor debe valorar los scopes solo dentro del alcance declarable por sus entradas actuales y decidir si la interfaz congelada puede aceptarse como modelo parcial.

## Corrección que sí cabe en el contrato

El hallazgo de prorrateo familiar de W5-IP-24 sí se resuelve sin tocar metadata. El scope recibe la cuota individual, la lista de cuotas ITSGF familiares y el indicador de tributación conjunta. La reducción primero se limita al exceso familiar o al 80 % de la cuota agregada, y después se prorratea según la cuota individual sobre la familiar. La conversión final a `money` se hace una sola vez. Se añadió una regresión con una reducción familiar de 70.000 euros, un tope familiar de 80.000 euros y una cuota individual de 50.000 euros: la reducción individual es 35.000 euros.
