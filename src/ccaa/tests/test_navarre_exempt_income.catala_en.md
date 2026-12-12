> Using Navarre_exempt_income

# Tests (Coder) — W2-NA-02. Límites cuantitativos del art. 7 y total exento

Los cuatro umbrales en dinero del ticket se prueban en sus tres puntos de frontera: `u - 0,01`, `u` y
`u + 0,01`. El de 20.000 euros aparece dos veces en el texto —el art. 7.x) y cada uno de los dos
párrafos numerados del art. 7.z)—, así que se prueba en cada precepto por separado, y además con los
dos grupos de ayudas agrarias a la vez para fijar que son límites «máximo y conjunto» independientes
(decisión 6 del módulo). `$0` se prueba en `$0` y en `$0.01`, que es el importe positivo más pequeño
que deja pasar la acotación.

| Umbral | Precepto | Entrada que lo activa | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$180,000.00` | art. 7.c), párrafo cuarto | indemnización de cuantía obligatoria | 179.999,99 € / 180.000,00 € / 180.000,00 € |
| `$60,000.00` | art. 7.n), párrafo tercero | rendimientos devengados en el extranjero | 59.999,99 € / 60.000,00 € / 60.000,00 € |
| `$30,000.00` | art. 7.w), párrafo último | premio por una invención | 29.999,99 € / 30.000,00 € / 30.000,00 € |
| `$20,000.00` | art. 7.x), primer párrafo | rentas destinadas a participaciones | 19.999,99 € / 20.000,00 € / 20.000,00 € |
| `$20,000.00` | art. 7.z).1.º, párrafo segundo | ayudas FEAGA y FEADER | 19.999,99 € / 20.000,00 € / 20.000,00 € |
| `$20,000.00` | art. 7.z).2.º, párrafo segundo | ayudas a la transformación de flotas | 19.999,99 € / 20.000,00 € / 20.000,00 € |
| `$0` y `$0.01` | arts. 7.c) a 7.z) | cada entrada, a cero y a un céntimo | 0,00 € / el propio céntimo |

Los importes esperados no llevan cálculo: cada salida es el mínimo entre la renta recibida y el tope
legal, con suelo en cero, sin producto ni división que redondear (ADR 003 §3.b). La única suma del
módulo es la de los dos grupos del art. 7.z), que se hace sobre importes ya acotados.

La clase de entrada del ticket (`negative_money`) se cubre con rentas negativas en los dos *scope*: un
dato fuera de dominio del llamador queda exento en `$0.00` y no resta de otra renta (ADR 003 §4.1).

## 1. Artículo 7.c) — límite de 180.000 euros de la indemnización exenta

```catala
#[test]
declaration scope Test_W2NA02_7C_Frontera_Inferior:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7C_Frontera_Inferior:
  # Frontera `u - 0,01`: la cuantía obligatoria de 179.999,99 euros está por debajo del tope del
  # párrafo cuarto del art. 7.c) y queda exenta entera, aunque el trabajador haya percibido más.
  definition result.dismissal_indemnity equals $250,000.00
  definition result.legally_mandatory_dismissal_indemnity equals $179,999.99
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_dismissal_indemnity = $179,999.99
```

```catala
#[test]
declaration scope Test_W2NA02_7C_En_El_Limite:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7C_En_El_Limite:
  # Frontera `u`: «tendrá como límite máximo la cantidad de 180.000 euros»; al llegar al tope la
  # indemnización exenta es el tope entero.
  definition result.dismissal_indemnity equals $250,000.00
  definition result.legally_mandatory_dismissal_indemnity equals $180,000.00
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_dismissal_indemnity = $180,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_7C_Frontera_Superior:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7C_Frontera_Superior:
  # Frontera `u + 0,01`: un céntimo por encima del tope ya no se exime; el exceso tributa como
  # rendimiento del trabajo.
  definition result.dismissal_indemnity equals $250,000.00
  definition result.legally_mandatory_dismissal_indemnity equals $180,000.01
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_dismissal_indemnity = $180,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_7C_Exenta_No_Supera_Lo_Satisfecho:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7C_Exenta_No_Supera_Lo_Satisfecho:
  # Decisión 2 del módulo: no puede quedar exento más de lo efectivamente percibido, así que la
  # exención se acota también por la indemnización satisfecha (150.000,00 euros).
  definition result.dismissal_indemnity equals $150,000.00
  definition result.legally_mandatory_dismissal_indemnity equals $200,000.00
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_dismissal_indemnity = $150,000.00
```

## 2. Artículo 7.n) — límite de 60.000 euros de los trabajos en el extranjero

```catala
#[test]
declaration scope Test_W2NA02_7N_Frontera_Inferior:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7N_Frontera_Inferior:
  # Frontera `u - 0,01`: 59.999,99 euros de retribuciones devengadas en el extranjero quedan exentos
  # enteros.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $59,999.99
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_foreign_work_income = $59,999.99
```

```catala
#[test]
declaration scope Test_W2NA02_7N_En_El_Limite:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7N_En_El_Limite:
  # Frontera `u`: «con el límite máximo de 60.000 euros anuales».
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $60,000.00
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_foreign_work_income = $60,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_7N_Frontera_Superior:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7N_Frontera_Superior:
  # Frontera `u + 0,01`: el céntimo que pasa del límite queda fuera de la exención.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $60,000.01
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_foreign_work_income = $60,000.00
```

## 3. Artículo 7.w) — límite de 30.000 euros por invención

```catala
#[test]
declaration scope Test_W2NA02_7W_Frontera_Inferior:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7W_Frontera_Inferior:
  # Frontera `u - 0,01`: el premio por la invención queda exento entero por debajo del tope.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $29,999.99
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_invention_reward_income = $29,999.99
```

```catala
#[test]
declaration scope Test_W2NA02_7W_En_El_Limite:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7W_En_El_Limite:
  # Frontera `u`: «El límite máximo será de 30.000 euros por cada una de las invenciones realizadas».
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $30,000.00
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_invention_reward_income = $30,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_7W_Frontera_Superior:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7W_Frontera_Superior:
  # Frontera `u + 0,01`: el tope muerde y deja fuera el céntimo que lo supera.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $30,000.01
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_invention_reward_income = $30,000.00
```

## 4. Artículo 7.x) — límite de 20.000 euros de las rentas destinadas a participaciones

```catala
#[test]
declaration scope Test_W2NA02_7X_Frontera_Inferior:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7X_Frontera_Inferior:
  # Frontera `u - 0,01`: 19.999,99 euros destinados a la adquisición de participaciones quedan exentos.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $19,999.99
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_share_purchase_income = $19,999.99
```

```catala
#[test]
declaration scope Test_W2NA02_7X_En_El_Limite:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7X_En_El_Limite:
  # Frontera `u`: «con un límite de 20.000 euros anuales».
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $20,000.00
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_share_purchase_income = $20,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_7X_Frontera_Superior:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7X_Frontera_Superior:
  # Frontera `u + 0,01`: el exceso sobre los 20.000 euros no está exento y regulariza conforme al
  # art. 83.4.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $20,000.01
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_share_purchase_income = $20,000.00
```

## 5. Artículo 7.z).1.º — límite de 20.000 euros de las ayudas FEAGA y FEADER

```catala
#[test]
declaration scope Test_W2NA02_7Z1_Frontera_Inferior:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7Z1_Frontera_Inferior:
  # Frontera `u - 0,01`: sin ayudas de transformación de flotas, las agrarias quedan exentas enteras por
  # debajo de su límite.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $19,999.99
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_agricultural_aids = $19,999.99
```

```catala
#[test]
declaration scope Test_W2NA02_7Z1_En_El_Limite:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7Z1_En_El_Limite:
  # Frontera `u`: «El importe máximo y conjunto de la exención correspondiente a las ayudas citadas en
  # el párrafo anterior no podrá superar 20.000 euros».
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $20,000.00
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_agricultural_aids = $20,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_7Z1_Frontera_Superior:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7Z1_Frontera_Superior:
  # Frontera `u + 0,01`: el céntimo que supera el límite del primer párrafo numerado queda fuera.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $20,000.01
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_agricultural_aids = $20,000.00
```

## 6. Artículo 7.z).2.º — límite de 20.000 euros de las ayudas a la transformación de flotas

```catala
#[test]
declaration scope Test_W2NA02_7Z2_Frontera_Inferior:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7Z2_Frontera_Inferior:
  # Frontera `u - 0,01`: sin ayudas agrarias, las de flotas quedan exentas enteras por debajo de su
  # límite.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $19,999.99
  assertion result.exempt_agricultural_aids = $19,999.99
```

```catala
#[test]
declaration scope Test_W2NA02_7Z2_En_El_Limite:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7Z2_En_El_Limite:
  # Frontera `u`: el segundo párrafo numerado repite el mismo límite para su propio grupo de ayudas.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $20,000.00
  assertion result.exempt_agricultural_aids = $20,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_7Z2_Frontera_Superior:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7Z2_Frontera_Superior:
  # Frontera `u + 0,01`: el exceso sobre el límite de las ayudas de flotas no está exento.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $20,000.01
  assertion result.exempt_agricultural_aids = $20,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_7Z_Dos_Limites_Conjuntos:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7Z_Dos_Limites_Conjuntos:
  # Decisión 6 del módulo: los dos párrafos numerados dicen, cada uno, que el importe «máximo y
  # conjunto» de sus ayudas no podrá superar 20.000 euros, así que cada grupo tiene su propio límite y
  # la salida suma los dos importes ya acotados.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $20,000.00
  definition result.fleet_conversion_aid equals $20,000.00
  assertion result.exempt_agricultural_aids = $40,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_7Z_Dos_Limites_Conjuntos_Superados:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_7Z_Dos_Limites_Conjuntos_Superados:
  # Con los dos grupos un céntimo por encima de su límite, cada uno aporta 20.000,00 euros y el céntimo
  # sobrante de cada grupo queda fuera.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $20,000.01
  definition result.fleet_conversion_aid equals $20,000.01
  assertion result.exempt_agricultural_aids = $40,000.00
```

## 7. Suelo: cero y un céntimo en cada entrada

```catala
#[test]
declaration scope Test_W2NA02_Cero_En_Todas_Las_Entradas:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_Cero_En_Todas_Las_Entradas:
  # Art. 7 con todas las rentas a `$0`: ninguna exención es negativa ni inventa un importe.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_dismissal_indemnity = $0.00
```

```catala
#[test]
declaration scope Test_W2NA02_Cero_Todas_Las_Salidas:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_Cero_Todas_Las_Salidas:
  # Las cinco salidas a `$0`, para fijar que el suelo del ADR 003 §4.1 se aplica en cada una y
  # que el límite de 20.000 euros del art. 7.z) no se activa con las dos ayudas a cero.
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals $0
  definition result.invention_reward_income equals $0
  definition result.share_purchase_income equals $0
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00
```

```catala
#[test]
declaration scope Test_W2NA02_Un_Centimo_En_Todas_Las_Entradas:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_Un_Centimo_En_Todas_Las_Entradas:
  # El importe positivo más pequeño que deja pasar la acotación: un céntimo en cada entrada no
  # llega a ningún tope y sale entero; el art. 7.z) suma los dos céntimos de sus dos grupos.
  # Es el segundo punto de la frontera `$0`, que va en `$0` y en `$0.01`.
  definition result.dismissal_indemnity equals $0.01
  definition result.legally_mandatory_dismissal_indemnity equals $0.01
  definition result.foreign_work_income equals $0.01
  definition result.invention_reward_income equals $0.01
  definition result.share_purchase_income equals $0.01
  definition result.feaga_feader_aid equals $0.01
  definition result.fleet_conversion_aid equals $0.01
  assertion result.exempt_dismissal_indemnity = $0.01
  assertion result.exempt_foreign_work_income = $0.01
  assertion result.exempt_invention_reward_income = $0.01
  assertion result.exempt_share_purchase_income = $0.01
  assertion result.exempt_agricultural_aids = $0.02
```

## 8. Importes negativos (`negative_money`): fuera de dominio del llamador

```catala
#[test]
declaration scope Test_W2NA02_Negativo_Rentas_Trabajo:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_Negativo_Rentas_Trabajo:
  # Una renta negativa no resta de las demás rentas exentas: cada una se acota en `$0` (ADR 003
  # §4.1).
  definition result.dismissal_indemnity equals $0
  definition result.legally_mandatory_dismissal_indemnity equals $0
  definition result.foreign_work_income equals -$1,234.56
  definition result.invention_reward_income equals -$30,000.00
  definition result.share_purchase_income equals -$0.01
  definition result.feaga_feader_aid equals $0
  definition result.fleet_conversion_aid equals $0
  assertion result.exempt_foreign_work_income = $0.00
```

```catala
#[test]
declaration scope Test_W2NA02_Negativo_Todas_Las_Salidas:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope Test_W2NA02_Negativo_Todas_Las_Salidas:
  # Todas las entradas negativas: las cinco salidas quedan en `$0.00`, también la suma del
  # art. 7.z), que no compensa un grupo con el otro.
  definition result.dismissal_indemnity equals -$1,000.00
  definition result.legally_mandatory_dismissal_indemnity equals -$1,000.00
  definition result.foreign_work_income equals -$1,000.00
  definition result.invention_reward_income equals -$1,000.00
  definition result.share_purchase_income equals -$1,000.00
  definition result.feaga_feader_aid equals -$1,000.00
  definition result.fleet_conversion_aid equals -$1,000.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00
```

## 9. Total exento del artículo (`NavarreExemptIncome`)

```catala
#[test]
declaration scope Test_W2NA02_Total_Suma_Las_Dos_Partes:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope Test_W2NA02_Total_Suma_Las_Dos_Partes:
  # Art. 7: el total exento suma la renta exenta sin límite propio y la ya acotada por las cinco
  # letras del módulo; el art. 7 no reparte la exención entre contribuyentes (decisión 8).
  definition result.uncapped_exempt_income equals $5,000.00
  definition result.capped_exempt_income equals $2,500.00
  assertion result.exempt_income_total = $7,500.00
```

```catala
#[test]
declaration scope Test_W2NA02_Total_Cero:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope Test_W2NA02_Total_Cero:
  # Frontera `$0` del total: sin rentas exentas el resultado es cero.
  definition result.uncapped_exempt_income equals $0
  definition result.capped_exempt_income equals $0
  assertion result.exempt_income_total = $0.00
```

```catala
#[test]
declaration scope Test_W2NA02_Total_Un_Centimo:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope Test_W2NA02_Total_Un_Centimo:
  # Frontera `$0.01`: los dos céntimos se suman sin redondeo.
  definition result.uncapped_exempt_income equals $0.01
  definition result.capped_exempt_income equals $0.01
  assertion result.exempt_income_total = $0.02
```

```catala
#[test]
declaration scope Test_W2NA02_Total_Negativo:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope Test_W2NA02_Total_Negativo:
  # Importes negativos en las dos partes: cada una se acota en `$0` antes de sumar, de modo que un dato
  # negativo no resta de la otra parte (ADR 003 §4.1).
  definition result.uncapped_exempt_income equals -$1,234.56
  definition result.capped_exempt_income equals -$500.00
  assertion result.exempt_income_total = $0.00
```
