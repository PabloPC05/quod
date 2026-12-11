> Using Cantabria_depopulation_relocation_deductions

# Tests de frontera — W2-CB-14. Deducciones por traslado de residencia y por traslado por razón de
# estudios a municipios en riesgo de despoblamiento (arts. 2.11.3 y 2.11.4)

Los importes esperados están calculados a mano desde el texto de los dos apartados, sin ejecutar el
módulo. El art. 2.11.3 acumula 500 euros por cada contribuyente que traslade su residencia y aplica
después, una sola vez sobre el total, el tope de la parte autonómica de la cuota íntegra del trabajo
y de las actividades económicas (Manual práctico de Renta 2025: en conjunta el límite «es único para
la declaración en su conjunto [...] y se aplicará al importe total de la deducción (1.000 euros)»).
El art. 2.11.4 acumula 200 euros por hijo computado, multiplica la suma por la fracción de reparto y
convierte a `money` una sola vez (ADR 003 §3.d.1).

**Art. 2.11.3: los 500 euros, el tope y el contador.** La cuantía legal se prueba por el importe que
produce —un contribuyente da 500,00 euros y dos dan 1.000,00— y el tope de la cuota en sus tres
puntos sobre el total acumulado: 499,99 euros de cuota dejan 499,99, 500,00 dan los 500 íntegros y
500,01 se recortan a 500,00. Con dos contribuyentes los tres puntos del tope único de la declaración
son 999,99, 1.000,00 y 1.000,01. La cuota `$0` se prueba en `$0` y en `$0.01`, y la cuota negativa
deja la deducción en 0,00 (ADR 003 §4.1). Un contador de contribuyentes negativo no resta cuantía a
los que sí trasladan su residencia, y sin el supuesto de hecho —traslado no motivado por una
actividad laboral— la deducción es nula aunque la cuota sea holgada.

**Art. 2.11.4: los 200 euros, la mitad y los requisitos del llamador.** La cuantía se prueba por el
importe que produce (un hijo da 200,00 euros, dos dan 400,00 y tres con la mitad dan 300,00) y el
prorrateo en el céntimo que lo rodea, con tres hijos: el 49,999 % de 600 euros da 299,99, el 50 %
exacto da 300,00 y el 50,001 % da 300,01, que es el único redondeo de la cadena. La fracción nula
deja 0,00 y la de una cienmilésima —el céntimo de deducción— da 0,01; la que excede de la unidad se
acota en 1 y la negativa deja 0,00 (ADR 003 §3.e.2 y §4.1).

**Umbrales que el módulo no puede probar.** El límite de rentas anuales de 8.000 euros y la edad
menor de veinticinco años del hijo entran agregados en `eligible_studying_children` por la
`catala-metadata` congelada: el módulo recibe un contador, no rentas ni fechas, y no compara los dos
umbrales (ADR 003 §4.2). Sus tres puntos quedan fijados en el contrato de la entrada y se documentan
en los dos tests correspondientes: 7.999,99 euros de rentas anuales computan, y 8.000,00 y 8.000,01
no, porque el texto excluye las rentas «iguales o superiores a 8.000 euros»; y el hijo que cumple
veinticinco años en la fecha de devengo deja de computar (ADR 003 §1.3). El cómputo de la edad, que
se hace de fecha a fecha hasta el |2026-12-31|, queda del lado del llamador.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con la cuota íntegra negativa y
el contador de contribuyentes negativo del art. 2.11.3 y con la fracción de reparto y el contador de
hijos negativos del art. 2.11.4, que dejan la deducción en 0,00; y `boundary_dates`, con la frontera
de los veinticinco años anclada al |2026-12-31|, que es fin de mes y fecha de devengo, y con el
cómputo de fecha a fecha del |2001-12-31| al |2026-12-31|.

## Artículo 2.11.3. Deducción por traslado de la residencia habitual por motivos laborales

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Sin_Supuesto_De_Hecho:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Sin_Supuesto_De_Hecho:
  # Art. 2.11.3: sin traslado motivado por una actividad por cuenta ajena o propia no hay derecho a
  # la deducción, aunque el contribuyente resida en un municipio afectado y la cuota sea holgada. La
  # deducción es 0,00: el supuesto de hecho no concurre.
  definition result.moved_to_depopulation_municipality_for_work equals false
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  assertion result.depopulation_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Un_Contribuyente:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Un_Contribuyente:
  # Art. 2.11.3: «El contribuyente podrá deducirse 500 euros en el periodo impositivo en el que se
  # produzca el cambio de residencia y en el siguiente». Un contribuyente que traslada su residencia
  # da la cuantía legal completa, 500,00 euros, cuando la cuota íntegra del trabajo y de actividades
  # económicas la cubre con holgura.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  assertion result.depopulation_relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Dos_Contribuyentes_En_Conjunta:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Dos_Contribuyentes_En_Conjunta:
  # Art. 2.11.3, párrafo final: la deducción «se aplicará [...] por cada uno de los contribuyentes
  # que traslade su residencia». Dos cónyuges que trasladan la suya en el mismo período acumulan
  # 1.000,00 euros, el importe que el Manual 2025 toma como referencia del tope en conjunta.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  assertion result.depopulation_relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Cuota_Cero:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Cuota_Cero:
  # Art. 2.11.3, párrafo sexto: la deducción «no podrá exceder de la parte autonómica de la cuota
  # íntegra». El importe `$0` se prueba en `$0`: sin cuota íntegra del trabajo y de actividades
  # económicas el tope es 0,00 y la deducción también.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $0
  assertion result.depopulation_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Cuota_Un_Centimo:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Cuota_Un_Centimo:
  # El otro extremo del importe `$0`: un céntimo de cuota íntegra da un céntimo de deducción, porque
  # el tope muerde antes que la cuantía legal de 500,00 euros. Art. 2.11.3, párrafo sexto.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $0.01
  assertion result.depopulation_relocation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Tope_Menos_Un_Centimo:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Tope_Menos_Un_Centimo:
  # `u - 0,01` del tope de los 500 euros: 499,99 euros de cuota íntegra se deducen íntegros y la
  # deducción no llega a la cuantía legal. Art. 2.11.3, párrafo sexto.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $499.99
  assertion result.depopulation_relocation_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Tope_Exacto:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Tope_Exacto:
  # `u` del tope: 500,00 euros de cuota íntegra igualan la cuantía legal y la deducción es 500,00.
  # Art. 2.11.3, párrafo sexto.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $500.00
  assertion result.depopulation_relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Tope_Mas_Un_Centimo:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Tope_Mas_Un_Centimo:
  # `u + 0,01` del tope: con 500,01 euros de cuota íntegra el exceso no se deduce y el importe se
  # queda en la cuantía legal de 500,00. Art. 2.11.3, párrafo sexto.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $500.01
  assertion result.depopulation_relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Conjunta_Tope_Unico_Menos_Un_Centimo:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Conjunta_Tope_Unico_Menos_Un_Centimo:
  # `u - 0,01` del tope único de la declaración conjunta: con dos contribuyentes el límite son los
  # 1.000 euros del Manual 2025, de modo que 999,99 euros de cuota íntegra se deducen íntegros y por
  # debajo de la cuantía acumulada. Art. 2.11.3, párrafo final.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $999.99
  assertion result.depopulation_relocation_deduction = $999.99
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Conjunta_Tope_Unico_Exacto:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Conjunta_Tope_Unico_Exacto:
  # `u` del tope único de la declaración conjunta: 1.000,00 euros de cuota íntegra igualan la
  # deducción acumulada de los dos contribuyentes. Art. 2.11.3, párrafo final.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $1,000.00
  assertion result.depopulation_relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Conjunta_Tope_Unico_Mas_Un_Centimo:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Conjunta_Tope_Unico_Mas_Un_Centimo:
  # `u + 0,01` del tope único de la declaración conjunta: 1.000,01 euros de cuota íntegra no elevan
  # la deducción por encima de los 1.000 euros acumulados. Art. 2.11.3, párrafo final.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $1,000.01
  assertion result.depopulation_relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Cuota_Negativa:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Cuota_Negativa:
  # Clase `negative_money`: una cuota íntegra negativa es un dato fuera de dominio del llamador. El
  # suelo en `$0` (ADR 003 §4.1) deja la deducción en 0,00 y no la convierte en un importe a
  # ingresar. Art. 2.11.3, párrafo sexto.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals -$1,000.00
  assertion result.depopulation_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Traslado_Contribuyentes_Negativos:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_W2CB14_Coder_Traslado_Contribuyentes_Negativos:
  # Clase `negative_money` en el contador: un número negativo de contribuyentes se acota en 0
  # (ADR 003 §4.1 y §4.4) y no resta cuantía a los contribuyentes que sí trasladan su residencia.
  # Art. 2.11.3, párrafo final.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals -1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  assertion result.depopulation_relocation_deduction = $0.00
```

## Artículo 2.11.4. Deducción por gastos de traslado por razón de estudios

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Sin_Hijos:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Sin_Hijos:
  # Art. 2.11.4: 200 euros «por cada hijo estudiante». Sin hijos que cumplan los requisitos el
  # contador llega a 0 y la deducción es 0,00 aunque la fracción de reparto sea la unidad.
  definition result.eligible_studying_children equals 0
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Un_Hijo_En_Conjunta:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Un_Hijo_En_Conjunta:
  # Art. 2.11.4: un hijo computado da la cuantía legal completa, 200,00 euros, en declaración
  # conjunta, donde no hay prorrateo y la fracción del llamador es la unidad.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Dos_Hijos_En_Conjunta:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Dos_Hijos_En_Conjunta:
  # Art. 2.11.4: la cuantía es acumulativa por hijo, de modo que dos hijos dan 400,00 euros.
  definition result.eligible_studying_children equals 2
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Un_Hijo_Individual_Mitad:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Un_Hijo_Individual_Mitad:
  # Art. 2.11.4, párrafo segundo: «En el caso de tributación individual esta deducción se prorrateará
  # por mitad a cada progenitor». Un hijo con la mitad de la deducción son 100,00 euros.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 0.5
  assertion result.depopulation_studies_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Tres_Hijos_Mitad_Menos_Un_Centimo:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Tres_Hijos_Mitad_Menos_Un_Centimo:
  # `0,5 - 0,00001` del prorrateo, con tres hijos para que el céntimo sea observable: 600 euros por
  # el 49,999 % dan 299,994, que redondea a 299,99. Art. 2.11.4, párrafo segundo, y ADR 003 §3.d.1.
  definition result.eligible_studying_children equals 3
  definition result.prorated_share equals 0.49999
  assertion result.depopulation_studies_deduction = $299.99
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Tres_Hijos_Mitad:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Tres_Hijos_Mitad:
  # La mitad exacta del texto legal con tres hijos: 600 euros por el 50 % dan 300,00.
  # Art. 2.11.4, párrafo segundo.
  definition result.eligible_studying_children equals 3
  definition result.prorated_share equals 0.5
  assertion result.depopulation_studies_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Tres_Hijos_Mitad_Mas_Un_Centimo:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Tres_Hijos_Mitad_Mas_Un_Centimo:
  # `0,5 + 0,00001` del prorrateo: 600 euros por el 50,001 % dan 300,006, que redondea a 300,01.
  # Art. 2.11.4, párrafo segundo, y ADR 003 §3.d.1.
  definition result.eligible_studying_children equals 3
  definition result.prorated_share equals 0.50001
  assertion result.depopulation_studies_deduction = $300.01
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Fraccion_Nula:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Fraccion_Nula:
  # El importe `$0` de la cadena se prueba en `$0`: una fracción de reparto nula deja la deducción en
  # 0,00 aunque el hijo compute. Art. 2.11.4, párrafo segundo.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 0.0
  assertion result.depopulation_studies_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Fraccion_Un_Centimo:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Fraccion_Un_Centimo:
  # El otro extremo del importe `$0`: una fracción de una cienmilésima sobre un hijo da 200 euros por
  # 0,00005, un céntimo exacto de deducción. Art. 2.11.4, párrafo segundo.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 0.00005
  assertion result.depopulation_studies_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Fraccion_Sobre_La_Unidad:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Fraccion_Sobre_La_Unidad:
  # La acotación superior en [0, 1] (ADR 003 §3.e.2): una fracción de 1,5 no duplica la deducción y
  # se queda en la cuantía íntegra de un hijo, 200,00 euros. Art. 2.11.4, párrafo segundo.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 1.5
  assertion result.depopulation_studies_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Fraccion_Dos_Hijos_Sobre_La_Unidad:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Fraccion_Dos_Hijos_Sobre_La_Unidad:
  # El límite superior de la acotación con dos hijos: una fracción de 2,0 se acota en 1 y la
  # deducción se queda en los 400,00 euros de la cuantía legal acumulada. ADR 003 §3.e.2.
  definition result.eligible_studying_children equals 2
  definition result.prorated_share equals 2.0
  assertion result.depopulation_studies_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Hijos_Negativos:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Hijos_Negativos:
  # Clase `negative_money` en el contador: un número negativo de hijos se acota en 0 (ADR 003 §4.1 y
  # §4.4) y deja la deducción en 0,00. Art. 2.11.4.
  definition result.eligible_studying_children equals -2
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Fraccion_Negativa:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Fraccion_Negativa:
  # Clase `negative_money` en la fracción de reparto: el suelo en `[0, 1]` (ADR 003 §3.e.2 y §4.1)
  # deja la deducción en 0,00 y no la convierte en un importe a ingresar.
  definition result.eligible_studying_children equals 2
  definition result.prorated_share equals -0.5
  assertion result.depopulation_studies_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Rentas_Bajo_El_Umbral:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Rentas_Bajo_El_Umbral:
  # `u - 0,01` del límite de rentas del hijo: con $7,999.99 de rentas anuales el hijo no alcanza el
  # umbral y computa, de modo que la deducción es la cuantía legal de 200,00 euros. Art. 2.11.4: el
  # texto excluye a quien tenga rentas «iguales o superiores a 8.000 euros», así que el límite es
  # estricto por arriba y el hijo de $7,999.99 entra (ADR 003 §1.1).
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Rentas_En_El_Umbral:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Rentas_En_El_Umbral:
  # `u` del límite de rentas del hijo: con $8,000.00 de rentas anuales el hijo queda fuera del
  # cómputo —el texto dice «iguales o superiores a 8.000 euros»— y el contador que entrega el
  # llamador es 0, de modo que la deducción es 0,00. Art. 2.11.4.
  definition result.eligible_studying_children equals 0
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Rentas_Sobre_El_Umbral:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Rentas_Sobre_El_Umbral:
  # `u + 0,01` del límite de rentas del hijo: con $8,000.01 de rentas anuales el hijo sigue fuera y
  # la deducción es 0,00. Art. 2.11.4.
  definition result.eligible_studying_children equals 0
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Edad_Menor_De_Veinticinco:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Edad_Menor_De_Veinticinco:
  # Clase `boundary_dates`, lado que computa: el hijo nace el |2002-01-01| y en la fecha de devengo
  # del ejercicio, |2026-12-31|, ha cumplido veinticuatro años y cumple los veinticinco al día
  # siguiente, de modo que el llamador lo cuenta y la deducción es 200,00 euros. Art. 2.11.4:
  # «menor de 25 años» es `completed_age < 25` anclado al devengo (ADR 003 §1.3), así que el día del
  # veinticinco cumpleaños ya queda fuera y el anterior entra.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB14_Coder_Estudios_Edad_Al_Cumplir_Veinticinco:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_W2CB14_Coder_Estudios_Edad_Al_Cumplir_Veinticinco:
  # Clase `boundary_dates`, lado que no computa: el hijo nace el |2001-12-31| y cumple veinticinco
  # años justo en la fecha de devengo, |2026-12-31| —cómputo de fecha a fecha—, así que deja de ser
  # «menor de 25 años» (ADR 003 §1.3), el contador llega a 0 y la deducción es 0,00. Art. 2.11.4.
  definition result.eligible_studying_children equals 0
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $0.00
```
