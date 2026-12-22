# Corrección de `W2-IB-12` — el prorrateo de la adopción en tributación conjunta

Rama `fix/ib12-adopcion-conjunta`, base `origin/main` **`657b40b2`**. Responde al hallazgo del
auditor de la tanda (`docs/ticket_reports/W2-IB-12__auditor.json`, duda `media` del art. 6 quater.3):
el reparto de la deducción por adopción se gobernaba solo por `taxpayers_sharing_deduction` y no se
combinaba con `filing_mode`. **No es validación AEAT, no marca el ticket `auditado` y no toca la
cola.**

## 1. Qué entra y qué no

| Pieza | Estado aquí |
| :--- | :--- |
| Condición de modalidad en el reparto del art. 6 quater.3 | **entra**: `src/ccaa/2026/illes_balears/balearicislands_birth_and_adoption_deductions.catala_en.md` |
| Decisión de modelado 12 del módulo (por qué y qué queda fuera) | **entra**, en el mismo fichero |
| Dos casos discriminantes nuevos del Oracle (conjunta con dos y con tres contribuyentes) | **entra**: `src/ccaa/tests/test_balearicislands_birth_and_adoption_deductions_oracle.catala_en.md` |
| Dos filas y una nota en la tabla de derivación del §3.2 del Oracle | **entra**, mismo fichero |
| Cierre de auditor del ticket actualizado con la corrección | **entra**: `docs/ticket_reports/W2-IB-12__auditor.json` |
| Recongelado de la interfaz para el art. 6 ter.5 §2 y el art. 6 quater.4 §2 | **no entra**: es del Planner (§5) |
| `docs/COVERAGE.md` | **no se toca**: el ticket sigue `pendiente` (§5) |
| `catala-metadata`, `produces`/`consumes`, backlog, scheduler, `docs/PLAN.md` | **no se tocan** |

## 2. El defecto

El art. 6 quater.3 del Decreto Legislativo 1/2014
(`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:734`) dice:

> «3. Cuando concurran dos contribuyentes con derecho a la deducción **y no opten por la tributación
> conjunta**, el importe se prorrateará entre estos a partes iguales.»

La implementación prorrateaba siempre:

```catala
  consequence equals
    Money.max of ($0,
      ($1.00
       * (full_deduction
          * (1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))))
```

Con `filing_mode = Joint` y `taxpayers_sharing_deduction = 2`, el tercer hijo de una declaración
conjunta daba 500,00 euros donde el texto da 1.500,00. El reparto no es «por número de
contribuyentes»: es un reparto de la declaración **individual**, y el art. 6 quater.4, párrafo
segundo, dice qué pasa en la conjunta:

> «Si se da esta circunstancia y la declaración es conjunta, la deducción será la suma de la que
> correspondería a cada uno si la declaración fuera individual.»

Con el mismo orden de hijo, esa suma es 2 × 450,00 = 900,00: el importe íntegro del apartado 1.

**Por qué el conjunto de tests no lo veía.** Los veintitrés casos de adopción del fichero del Coder
y los del Oracle declaran el reparto (>1 contribuyente) únicamente en tributación individual; lo
comprobé caso a caso antes de tocar el módulo. Un defecto que ningún caso puede alcanzar no es un
defecto del Oracle: es un hueco de la matriz de casos, y se cierra con el par que discrimina.

## 3. La corrección

```catala
  consequence equals
    Money.max of ($0,
      ($1.00
       * (full_deduction
          * (if filing_mode = Individual
             then 1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))
             else 1.0))))
```

- No cambia la `catala-metadata` congelada: `filing_mode` ya era una entrada del scope (la usa el
  límite de renta del apartado 5), así que no hay recongelado ni campo nuevo.
- No cambia ninguna otra magnitud: el nacimiento (art. 6 ter.4) sigue usando su propia fracción fija
  del 50 %, que no depende de la modalidad; el límite de renta, el tope del 20 % y las excepciones
  del art. 6 quater.8 quedan intactos.
- El divisor sigue blindado con `Integer.max of (n, 1)` (ADR 003 §4.4) y la conversión a `money`
  sigue siendo única, al final (ADR 003 §3.d.1).

## 4. El caso que discrimina

Dos casos nuevos en el fichero del Oracle, con los mismos datos y distinta modalidad:

| Caso | Entrada | Antes | Después |
| :--- | :--- | ---: | ---: |
| `…_Adoption_Two_Taxpayers_First_450_00` (ya existía) | orden 1, 2 contribuyentes, `Individual` | $450.00 | $450.00 |
| `…_Adoption_Two_Taxpayers_Joint_900_00` (nuevo) | orden 1, 2 contribuyentes, `Joint` | $450.00 | **$900.00** |
| `…_Adoption_Three_Taxpayers_Joint_1500_00` (nuevo) | orden 3, 3 contribuyentes, `Joint` | $500.00 | **$1,500.00** |

El par de las dos primeras filas es la prueba: mover `filing_mode` sin mover nada más cambia el
resultado, y con la implementación anterior las dos daban lo mismo. El caso no se ha ajustado desde
la implementación: se deriva de los arts. 6 quater.3 y 6 quater.4, y su comentario lleva la cuenta.

## 5. Lo que no se puede modelar y bloquea el cierre

El art. 6 ter.5, párrafo segundo, y el art. 6 quater.4, párrafo segundo, mandan, cuando **el número de
hijos de cada progenitor da importes distintos**, sumar «la que correspondería a cada progenitor si la
declaración fuera individual». Con un solo `adopted_child_order` / `newborn_child_order` por scope no
es expresable: la suma de dos mitades de importes distintos exige dos órdenes (o el importe ya
resuelto por el llamador).

**Recongelado que lo cerraría** (propuesta para el Planner, no ejecutada aquí), en cualquiera de las
dos formas:

1. Sustituir el entero por una lista de órdenes —uno por progenitor con derecho— y publicar la suma;
   o
2. añadir un `input joint_filing_amount_precomputed content money` que el llamador rellene solo en
   la conjunta del supuesto del párrafo segundo, con la regla de que el scope lo usa tal cual y no lo
   vuelve a repartir.

Mientras no se recongele, **`W2-IB-12` sigue `pendiente` en `docs/COVERAGE.md`**: la corrección del
prorrateo es correcta y necesaria, pero el ticket no está completo y marcarlo `auditado` sería
declarar cubierto un supuesto que no lo está.

## 6. El 30 % que no es de estos artículos

Se revisó la atribución del 30 % de la categoría especial de familia numerosa, porque es la tentación
evidente al tocar estos dos artículos. En el texto fijado:

- **20 %**: art. 6 ter.3.b), párrafo segundo (`:682`) y art. 6 quater.5, párrafo segundo (`:740`),
  los dos artículos de este ticket. No hay 30 % en ninguno de los dos.
- **30 %**: art. 3 bis.3 (`:292`), art. 4.4 (`:368`) y art. 6 bis.6 (`:648`), que son de otros tres
  tickets.

Los tres módulos que sí llevan el 30 % lo aplican bien y sin acumularlo con el 20 %: W2-IB-04
(`balearicislands_rent_deductions`, `130 %` / `120 %`), W2-IB-07
(`balearicislands_education_deductions`, `1.3` / `1.2`) y W2-IB-11 (`balearicislands_care_deductions`,
`33.000 × 1,3 = 42.900` y `52.800 × 1,3 = 68.640`). W2-IB-12 usa `1.2` y solo `1.2`: correcto. No se
ha tocado ninguno de los tres módulos ajenos.

## 7. Pruebas ejecutadas

En este worktree, con el devShell de `flake.nix` (Catala 1.3.2) y `scripts/clerk_slot.sh`:

| Comprobación | Resultado |
| :--- | :--- |
| `clerk typecheck` (global) | rc=0, «Typechecking successful!» |
| `clerk test --backend ocaml\|python\|c` de los dos ficheros de W2-IB-12 | 135/135 en los tres (49 del Coder y 86 del Oracle) |
| `check_legal_text.py --file` del módulo | 0 avisos (36 párrafos revisados, 31 idénticos byte a byte) |
| `check_boundaries.py` | sin aviso para W2-IB-12 (238/244 en esta rama, que no trae las fronteras de la PR de cierres) |
| `collect_reports.py --strict` | en verde tras actualizar el cierre del ticket |

### 7.1 Salida medida

```
=== TYPECHECK ===
┌─[RESULT]─
│ Typechecking successful!
└─
=== BACKEND ocaml ===   OCaml   0 fallidos, 135 pasados, 135 totales (100 %)
=== BACKEND python ===  Python  0 fallidos, 135 pasados, 135 totales (100 %)
=== BACKEND c ===       C       0 fallidos, 135 pasados, 135 totales (100 %)
```

Los dos ficheros de W2-IB-12 suman 135 casos (49 del Coder y 86 del Oracle, dos de ellos nuevos en
esta rama). El comando exacto, por backend:

```
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk test --backend <ocaml|python|c> \
  src/ccaa/tests/test_balearicislands_birth_and_adoption_deductions.catala_en.md \
  src/ccaa/tests/test_balearicislands_birth_and_adoption_deductions_oracle.catala_en.md
```

**CI: bloqueado por facturación de GitHub Actions; ningún check de la PR está verde y este documento
no lo declara.**

## 8. Lo que esta rama no hace

- No marca `W2-IB-12` como `auditado` ni `validado_aeat`.
- No recongela la interfaz (§5): la propuesta queda escrita para el Planner.
- No toca los módulos de W2-IB-04, 07 ni 11 (§6), ni el prorrateo del nacimiento, que es una fracción
  legal fija del 50 % y no depende de la modalidad.
- No corrige las demás dudas del ticket (residencia fiscal del ejercicio anterior, inscripción en el
  Registro Civil, exclusión del hijo del cónyuge): son hechos del llamador sin campo en la interfaz y
  siguen declaradas en el cierre del auditor.
