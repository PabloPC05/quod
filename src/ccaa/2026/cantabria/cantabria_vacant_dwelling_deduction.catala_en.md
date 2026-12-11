> Module Cantabria_vacant_dwelling_deduction
> Using Fiscal_types

# W2-CB-13 — Deducción por el arrendamiento de viviendas vacías (art. 2.17)

La deducción de la cuota íntegra autonómica cántabra que premia poner en arrendamiento una vivienda
que llevaba vacía: 500 euros por cada inmueble destinado a ese arrendamiento, con el importe
prorrateado por el porcentaje de participación del contribuyente en la propiedad del inmueble. El
`scope` recibe la lista de inmuebles que ya reúnen los requisitos del apartado 4 y el límite de tres
viviendas del apartado 4.d), y publica el importe que corresponde al contribuyente. La aplicación a
la cuota líquida autonómica y su suma con el resto de deducciones son del ticket de cierre de la
comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), líneas 432 a 448 para el art. 2.17. Se omiten las notas
`<small>` de consolidación (historial de reformas), que no forman parte del texto articulado
(`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los requisitos del apartado 4 y la vacancia previa del apartado 1 son derecho a la deducción, no
   datos del importe.** La vivienda vacía al menos un año antes de la celebración del contrato, el
   arrendamiento sujeto a la Ley 29/1994 con una duración efectiva de tres años —o la excepción del
   nuevo contrato dentro de los seis meses siguientes y la suma de los dos períodos—, el arrendatario
   que no sea cónyuge ni pariente hasta el tercer grado, el precio mensual con anejos que no supere
   1.000 euros y la titularidad de no más de tres viviendas los resuelve el llamador (ADR 003 §4.2 y
   §4.4): la lista llega ya depurada y cada inmueble que no devenga la deducción no está en ella. El
   contrato de la estructura y el de la entrada lo dicen con la cita del precepto, de modo que la
   frontera queda fijada aunque el cómputo no viva en este `scope`.
2. **El límite de tres viviendas es por contribuyente y no un tope agregado del `scope`.** El
   apartado 4.d) limita el número de inmuebles del titular, incluida la tributación conjunta, en la
   que la titularidad se valora de forma individualizada para cada declarante: es una precondición
   sobre la lista, no un recorte del importe, igual que en el resto de requisitos de la letra. El
   módulo no vuelve a contar los elementos ni publica un segundo importe.
3. **El prorrateo del apartado 3 se acota en `[0, 1]` por los dos extremos (ADR 003 §3.e.2 y
   §4.1).** Por abajo con `Decimal.max of 0.0, (…)`, que es además el suelo de cada sumando; por
   arriba con un `if` explícito, porque Catala 1.3.2 solo documenta `Decimal.max`
   (`docs/CATALA_1X_SPEC.md` §2). Una fracción de 1,5 no duplica la deducción de un inmueble y una
   negativa deja su sumando en cero. La misma fracción sirve para la plena propiedad y para el
   usufructo, porque el apartado 1 nombra a los dos y el apartado 3 no los distingue.
4. **Un solo redondeo de la cadena (ADR 003 §3.d.1).** El importe por inmueble, su suma y la
   conversión a `money` se componen en `decimal`, y la conversión a `money` se hace una única vez,
   al final. Encadenar dos productos sobre `money` redondearía dos veces y desviaría un céntimo el
   importe que la AEAT calcula de una sola vez.
5. **El suelo en `$0` se aplica a cada sumando y al resultado (ADR 003 §4.1).** Una fracción de
   participación negativa es un dato fuera de dominio del llamador (ADR 003 §4.4) y no puede restar
   del importe de los demás inmuebles; como las fracciones se acotan en `[0, 1]`, la suma es no
   negativa por construcción y el `Money.max of $0, (…)` del resultado cierra la regla.
6. **Una lista vacía da `$0`, sin una segunda regla ni una `exception`.** No hay un booleano de
   derecho a la deducción que negar en la regla base (`AGENTS.md` §1.2): sin inmuebles en la lista la
   suma vacía vale cero y el importe es 0,00.

## Texto literal

### Artículo 2. Apartado 17. Deducción por el arrendamiento de viviendas vacías.

17\. Deducción por el arrendamiento de viviendas vacías.

1\. Los contribuyentes propietarios o usufructuarios de viviendas vacías, durante al menos un año anterior a la celebración de un contrato de arrendamiento de vivienda sujeto a la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos, podrán deducir en la cuota íntegra autonómica 500 euros por cada uno de los bienes inmuebles destinados al arrendamiento de una vivienda.

2\. A estos efectos, se entenderá que una vivienda se encuentra vacía cuando no esté habitada, arrendada, en uso, ni afecta a actividades económicas.

3\. El importe de la deducción se prorrateará en función del porcentaje de participación en la propiedad del inmueble.

4\. Para aplicar esta deducción deberán cumplirse los siguientes requisitos:

a) El contrato de arrendamiento deberá tener una duración efectiva de al menos tres años. No obstante, no se perderá el derecho a la deducción en caso de que el contrato de arrendamiento tenga una duración inferior a tres años cuando dicho inmueble pase a estar en situación de expectativa de alquiler y vuelva a ser objeto de un nuevo contrato de arrendamiento de vivienda dentro del plazo de seis meses desde la finalización del anterior contrato, siempre que la suma de los periodos de duración de ambos contratos de arrendamiento sea de al menos tres años.

b) El arrendatario de la vivienda no podrá ser el cónyuge ni un pariente, por consanguinidad o por afinidad, hasta el tercer grado inclusive, del contribuyente.

c) Que el precio mensual del alquiler de la vivienda incluidos sus anejos no supere 1.000 euros.

d) Sólo podrán aplicar esta deducción los contribuyentes titulares de un máximo de tres viviendas.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-13`, huella `9a028d93d135960ea06ea880891fef9d191266de3daf6a74b2b2ce20e00aaf61`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration structure CantabriaVacantDwellingLease:
  # Art. 2.17.3: «El importe de la deducción se prorrateará en función del porcentaje de
  # participación en la propiedad del inmueble», tanto en plena propiedad como en usufructo. La
  # fracción se acota en [0, 1] (ADR 003 §4.1).
  data ownership_share content decimal

declaration scope CantabriaVacantDwellingRentalDeduction:
  # Art. 2.17.1: «podrán deducir en la cuota íntegra autonómica 500 euros por cada uno de los
  # bienes inmuebles destinados al arrendamiento de una vivienda». Un elemento por inmueble que
  # cumpla los requisitos del apartado 4 y el límite de tres viviendas por contribuyente.
  input qualifying_vacant_dwellings content list of CantabriaVacantDwellingLease
  internal deduction_amount content decimal
  output vacant_dwelling_rental_deduction content money
```

## Implementación

```catala
scope CantabriaVacantDwellingRentalDeduction:
  # Art. 2.17.1 y 2.17.3: 500 euros «por cada uno de los bienes inmuebles destinados al
  # arrendamiento de una vivienda», con el importe prorrateado «en función del porcentaje de
  # participación en la propiedad del inmueble». Los requisitos del apartado 4 y la vacancia del
  # apartado 1 no se reconstruyen aquí: la lista llega ya depurada (decisión 1) y su número máximo
  # de tres inmuebles es una precondición del llamador (decisión 2).
  #
  # La fracción de participación se acota en [0, 1] por los dos extremos (ADR 003 §3.e.2 y §4.1):
  # por abajo con `Decimal.max of 0.0, (…)`, que es también el suelo de cada sumando, y por arriba
  # con un `if` explícito, porque Catala 1.3.2 solo documenta `Decimal.max`
  # (`docs/CATALA_1X_SPEC.md` §2). La misma fracción vale para la plena propiedad y para el
  # usufructo, que el apartado 1 nombra al mismo nivel (decisión 3).
  #
  # Toda la cadena —el importe de cada inmueble y su suma— se arrastra en `decimal` y la conversión
  # a `money` es única, al final (ADR 003 §3.d.1; decisión 4). El suelo se pone en cada sumando por
  # separado para que una fracción fuera de dominio no reste del importe de los demás inmuebles
  # (ADR 003 §4.1; decisión 5). Sin inmuebles en la lista la suma vacía vale 0,00 (decisión 6).
  definition deduction_amount equals
    Decimal.sum of
      (map each lease among qualifying_vacant_dwellings to
        (Decimal.max of 0.0,
          (500.00
            * (Decimal.max of 0.0,
                (if lease.ownership_share > 1.0 then 1.0 else lease.ownership_share)))))

  # Art. 2.17.1: el importe que se deduce en la cuota íntegra autonómica, con la única conversión
  # de la cadena a `money` (ADR 003 §3.d.1) y el suelo en `$0` de toda deducción en cuota
  # (ADR 003 §4.1).
  definition vacant_dwelling_rental_deduction equals
    $1.00 * (Decimal.max of 0.0, deduction_amount)
```
