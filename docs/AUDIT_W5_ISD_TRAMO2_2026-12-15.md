# Revisión W5-ISD, segunda tanda — 15 de diciembre de 2026

**Estado: dos contratos recongelados, un umbral sin ancla retirado, una frase de contrato añadida y las
fronteras del Oracle completadas. Ningún módulo se declara `validado_aeat` y no hay ninguna afirmación
ante la AEAT:** sigue sin contrastarse ningún caso contra el Manual Práctico ni contra Renta WEB Open,
que es lo que `AGENTS.md` §3 exige para esa columna. GitHub Actions sigue bloqueado por facturación: las
puertas que no se pueden ejecutar allí se han ejecutado en local, sin desactivar ni saltar ninguna.

Base: `origin/main` `657b40b2` (comprobado ancestro de `HEAD`), worktree
`coverage-next-isd-next--460733cf6bc35a09`, rama `coverage/next-isd-next-20261215`. Catala 1.3.2 en el
devShell de `flake.nix`. Los builds se serializaron con `scripts/clerk_slot.sh` (dos plazas globales).

Esta pasada continúa `docs/AUDIT_W5_ISD_2026-12-15.md`, que dejó cinco módulos `auditado` y seis
`pendiente` con su motivo. Aquí se resuelven cuatro de esos seis motivos en su origen —el contrato del
Planner— y el sexto se documenta con el defecto localizado.

## 1. Qué cambia, y con qué ancla

| Ticket | Cambio | Precepto | Huella de la spec |
| :--- | :--- | :--- | :--- |
| `W5-ISD-02` | `IsdDonationTaxpayerKind` pasa a tres valores: `LegalEntityNotSubjectArticle3Two` declara la no sujeción del adquirente persona jurídica, en vez de publicar `DoneeOrFavouredParty` con un perceptor que no puede ser contribuyente | ISD arts. 3.2 y 5.b) (`sources/isd_29_1987/2026/BOE-A-1987-28141.md:130` y `:152`) | `946937da…1b254b` |
| `W5-ISD-GA-02` | `assets_covered_by_wealth_tax_business_exemption` (booleano) pasa a `wealth_tax_business_exemption_fraction` (`decimal` en `[0, 1]`); la reducción se multiplica por la fracción | Decreto Legislativo 1/2011, art. 8.Cuatro.d) y párrafo cuarto (`sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1008`) | `baf30469…761a56b` |
| `W5-ISD-GA-03` | se retira el umbral «4 años» de `boundary_thresholds` y de `threshold_articles`: no está en el articulado del ticket (Cinco fija 5 y 2 años; Nueve, 1 y 5; Siete se remite al estatuto) | arts. 8.Cinco, 8.Siete y 8.Nueve (`:1026`, `:1028`, `:1076`, `:1078`, `:1082`) | sin cambio |
| `W5-ISD-GA-01` | una frase de contrato sobre qué afirma y qué no afirma `regional_reductions_available`; ninguna fórmula cambia | art. 8.Uno y 8.Dos.1 y 2 | sin cambio |
| `W5-ISD-GA-04` | 15 casos nuevos en el fichero del Oracle para que las fronteras discriminen (tope de 118.750 / 237.500 con la discapacidad como única variable, umbral de 4.000 y suelo de 0,01) | art. 8.Ocho.1, 8.Ocho.2.f) y 8.Diez (`:1054`, `:1072`, `:1092-1104`) | sin cambio |

Las decisiones están en `docs/ADR/038-recongelado-isd-02-ga-02-y-umbral-ga-03.md`. El alcance no se
amplía: no entra ninguna adquisición `mortis causa` (art. 3.1.a) y la capa de Madrid no se toca
(`W5-ISD-MD-02` a `MD-05` siguen siendo esqueletos).

**Lo que se corrige del propio informe anterior.** Su §5 pedía «recongelado del Planner con un tercer
constructor» para `ISD-02` y «añadir el porcentaje de exención al contrato» para `GA-02`; eso es lo que
se hace aquí, y en el caso de `GA-02` con la escala de fracción de `ADR 003` §3.e.2, no con un porcentaje
0–100 que rompería la unidad del resto del repositorio. `GA-03` no se «arregla» buscando otro ancla: se
retira el umbral, porque sellar un plazo que el texto no fija es el defecto, no la solución.

## 2. Evidencia ejecutada

Todas las cifras son de esta máquina, sobre este árbol.

| Puerta | Resultado | Código |
| :--- | :--- | :---: |
| `python3 scripts/check_repo.py` | estructura, marcadores, backlogs, índice de símbolos y cierres en regla; 50 avisos, ninguno de esta tanda | 0 |
| `python3 scripts/check_contracts.py` | contratos coherentes (el `consumes` recongelado de `GA-02` ya cita el nombre y el tipo nuevos) | 0 |
| `python3 scripts/check_boundaries.py` | 238/244 tickets con las tres fronteras, 301/301 con sus clases de entrada | 0 |
| `python3 scripts/collect_reports.py --strict` | 789 informes, 2326 dudas (alta 0, media 853, baja 1473), 0 exigen ADR, 0 errores | 0 |
| `scripts/clerk_slot.sh clerk typecheck` | proyecto entero; solo avisos `Unused variable` de otros módulos | 0 |
| `python3 scripts/check_legal_text.py --file` · módulos tocados | `ISD-02` 18 párrafos / 9 idénticos / 1 aviso; `GA-02` 33 / 25 / 0; `GA-01` 31 / 22 / 0 | 0 |
| `clerk test` · seis ficheros de la capa gallega (`GA-01`, `GA-03`, `GA-04`), cuatro backends | 246/246 en cada backend | 0 |

El único aviso de `check_legal_text` es el que el propio script emite para toda condición negativa
(`src/isd/2026/isd_donation_taxpayer.catala_en.md:248`, `under condition not
recipient_is_physical_person`). No es un atajo anti-`Conflict`: es la forma de escribir el supuesto del
art. 3.2 —«obtenidos por personas jurídicas»— sobre un contrato que declara el hecho contrario, y así se
razona en la nota 9 del módulo, en el comentario del `definition` y en el `ADR 038` §1.

Detalle por fichero de test, con el recuento real de casos:

| Fichero | Backends | Casos |
| :--- | :--- | :---: |
| `src/isd/tests/test_isd_donation_taxpayer.catala_en.md` | interpret, ocaml, python, c | 16 |
| `src/isd/tests/test_isd_donation_taxpayer_oracle.catala_en.md` | idem | 18 |
| `src/ccaa/tests/test_galicia_isd_home_and_family_business_reductions.catala_en.md` | idem | 54 |
| `src/ccaa/tests/test_galicia_isd_home_and_family_business_reductions_oracle.catala_en.md` | idem | 63 |
| `src/ccaa/tests/test_galicia_isd_agrarian_and_forest_reductions{,_oracle}.catala_en.md` | idem | 246 junto con los de `GA-01` y `GA-04` |
| `src/ccaa/tests/test_galicia_isd_donation_reduction_rules{,_oracle}.catala_en.md` | idem | idem |
| `src/ccaa/tests/test_galicia_isd_new_business_and_fire_reductions_oracle.catala_en.md` | idem | 74 (59 → 74 con los casos nuevos) |

**Contrato congelado.** En los dos tickets recongelados, el bloque `catala-metadata` incrustado en el
módulo es el texto del fragmento más el único salto de línea final que impone la valla, y la huella
declarada en el fragmento es el SHA-256 del texto sin ese salto. Comprobado byte a byte al escribirlo y
vuelto a comprobar por el Auditor; `check_repo.py` valida las dos huellas.

## 3. Estado por módulo

| Ticket | Módulo | Antes | Ahora | Motivo |
| :--- | :--- | :--- | :--- | :--- |
| `W5-ISD-02` | `Isd_donation_taxpayer` | `pendiente` | `pendiente` | La auditoría independiente verificó fuente literal, huella, contrato y 34/34 en los cuatro backends, y **no lo cerró**: la base presumida con adquirente persona jurídica no está fijada por el contrato y el Coder la aseveraba (H-14). |
| `W5-ISD-GA-02` | `Galicia_isd_home_and_family_business_reductions` | `pendiente` | **`auditado`** | Auditoría independiente del contrato nuevo: 20 de 20 aserciones recalculadas a mano, 117/117 en los cuatro backends, un solo redondeo verificado con un caso que fallaría si se encadenara, y la cita del art. 8.Cuatro elegida frente a su párrafo gemelo del art. 7. |
| `W5-ISD-GA-01` | `Galicia_isd_donation_reduction_rules` | `pendiente` | **`auditado`** | La duda era una frase del Planner sobre el alcance del booleano; está escrita en el fragmento, en la nota 9 del módulo y en el `ADR 038` §4, sin tocar ninguna fórmula. |
| `W5-ISD-GA-03` | `Galicia_isd_agrarian_and_forest_reductions` | `pendiente` | **`auditado`** | La discrepancia era spec/fuente, no del módulo: retirado el umbral sin ancla, el articulado que el ticket cita queda cubierto por sus plazos reales (1, 2 y 5 años). |
| `W5-ISD-GA-04` | `Galicia_isd_new_business_and_fire_reductions` | `pendiente` | `pendiente` | Las fronteras ya discriminan, pero el Oracle ha localizado un **defecto de importe** en la letra f) que bloquea el cierre (H-11). |
| `W5-ISD-MD-01` | `Isd_madrid_relationship_assimilation` | `pendiente` | `pendiente` | Contrato y evidencia no lo permiten todavía: dos decisiones de modelado sin frase del Planner y una contradicción con dinero detrás (H-12 y H-13). |

**Criterio del cierre, para que no se lea como un ascenso arbitrario.** `GA-01` y `GA-03` se cierran
porque **su código no cambia en esta pasada**: lo que se corrige es el documento del Planner que los
bloqueaba, y la auditoría del 15 de diciembre —que ejecutó las puertas sobre exactamente ese código— sigue
siendo la evidencia vigente; sus seis ficheros de test se han vuelto a ejecutar hoy en los cuatro backends
(§2) y el recuento coincide. `GA-02` se cierra porque el Auditor independiente lo firmó con sus propias
cifras: 20 aserciones recalculadas a mano, 0 discrepancias y 117/117 en los cuatro backends. `ISD-02` **no**
se cierra porque la misma auditoría encontró un vértice que el contrato no fija y que el Coder aseveraba
(H-14): se retira la aserción en vez de inventar la lectura, y el módulo espera una frase del Planner.
`GA-04` y `MD-01` quedan bloqueados por H-11, H-12 y H-13, que son defectos o huecos de contrato
materiales, no dudas de redacción.

## 4. Hallazgos nuevos

| # | Hallazgo | Gravedad | Estado |
| :--- | :--- | :--- | :--- |
| H-11 | `W5-ISD-GA-04`: la reducción del art. 8.Diez exige `acquisition_formalized_in_public_deed` **sin mirar el importe** (`src/ccaa/2026/galicia/galicia_isd_new_business_and_fire_reductions.catala_en.md:296`), y la letra f) solo exige documento público «en aquellos supuestos en los que el valor de lo donado [...] exceda los 4.000 euros» (`:125`). Una donación de 3.000 euros sin escritura queda sin reducción, que es denegar lo que el texto concede. | media-alta (importe) | **bloqueado**: exige una frase del Planner sobre el sentido del booleano y una línea del Coder; no se toca en esta pasada |
| H-12 | `W5-ISD-MD-01`: la prelación entre las asimilaciones del art. 26.1 y 26.2 («manda el apartado que el artículo enuncia primero») es del modelo, no del BOE, y no está en la spec congelada. El fichero del Coder la afirma (`src/ccaa/tests/test_isd_madrid_relationship_assimilation.catala_en.md:193`) y el del Oracle se niega a afirmarla en el mismo supuesto. | media | **bloqueado**: una frase del Planner; no mueve ningún céntimo porque Madrid trata igual los grupos I y II |
| H-13 | `W5-ISD-MD-01`: siete casos construyen «menor en tutela o acogimiento» con 21, 22 o 90 años, que contradice el art. 26.2 («menores») y la nota 6 del propio módulo. La nota 6, además, declara fuera de alcance el acogimiento de mayores sin decirlo en el contrato: con un adulto el módulo asimila (0 % → 99 %) mientras la nota dice lo contrario. | media (importe si se usa) | **bloqueado**: dominio de la entrada en el recongelado de la tanda madrileña |
| H-14 | `W5-ISD-02`: con adquirente persona jurídica y los hechos del art. 4.2, `presumed_taxable_base` publica `Present` el importe del art. 4.2, que el precepto cuantifica «a favor de éstos» (los menores). El Oracle no lo asevera y lo escala; el Coder **sí** lo aseveraba con un importe. | media | **bloqueado**: falta una frase del Planner o un campo más; la aserción del Coder se ha retirado en esta pasada |
| H-17 | `W5-ISD-02`: el reverso de `recipient_is_physical_person` es más ancho que el art. 3.2 —«no persona física» incluye entes sin personalidad jurídica, que el precepto no nombra—. El contrato no tiene un hecho que los distinga. | baja | documentado en el `ADR 038` §1; no se inventa entrada |
| H-18 | La nota de escalado del fichero del Oracle citaba del `ADR 038` §1 una «frontera del dominio» que el ADR ya no dice, porque el diseño cambió de excepciones hermanas (con `Conflict`) a excepciones encadenadas (con prelación). Cita corregida en la misma pasada. | baja | **corregido en esta pasada** |
| H-15 | `W5-ISD-GA-02`: una fracción fuera de `[0, 1]` no está probada. El módulo publica el producto tal cual (`-0,1` no abre la reducción; `1,5` da más del 99 %) y el contrato lo declara dato fuera de dominio del llamador, sin recortarlo. | baja | documentado; el esperado fuera de dominio sería un dato inventado |
| H-16 | El informe anterior atribuía «0 avisos» a `check_legal_text` de los once módulos; con la condición negativa nueva, `ISD-02` emite ahora 1 aviso, que es el recordatorio genérico para `under condition not`. No es una divergencia de texto: el párrafo del art. 3.2 añadido sale idéntico al BOE (9 de 18 idénticos, antes 8 de 16). | baja | corregido aquí |

## 5. Dudas materiales bloqueadas, explícitas

1. **`W5-ISD-GA-04` / letra f)** (H-11). El contrato no dice si `acquisition_formalized_in_public_deed`
   significa «el requisito de forma está cumplido» —y entonces el módulo no debe leerlo bajo el umbral— o
   «la adquisición se formalizó en documento público», que es un hecho y no siempre exigible. Las dos
   lecturas dan importes distintos por debajo de 4.000 euros. **No se cierra y no se parchea el test.**
2. **`W5-ISD-MD-01` / prelación 26.1 frente a 26.2** (H-12). Sin frase del Planner, el Coder afirma una
   decisión que el BOE no contiene.
3. **`W5-ISD-MD-01` / dominio de `minor_under_guardianship_or_foster_care`** (H-13). Sin ella, la única
   vía al grupo II por el art. 26.2 pasa por entradas que el propio módulo excluye en su nota 6.
4. **`W5-ISD-02` / base presumida con persona jurídica** (H-14). El contrato simplifica adquirente y
   favorecido en un solo booleano; el importe no se asevera en ese vértice.
5. **`W5-ISD-GA-02` / fracción fuera de `[0, 1]`** (H-15). Documentada y no probada, a propósito: el
   ticket no tiene clase de entrada para ella y el esperado fuera de dominio sería un dato inventado. El
   Auditor pide que el contrato fije `[0, 1]` como precondición del llamador.
6. **`W5-ISD-02` / entes sin personalidad jurídica** (H-17). El reverso del contrato los trata como el
   art. 3.2, que solo nombra a las personas jurídicas.

## 6. Riesgos que siguen

1. **La prelación del art. 3.2 sobre el 4.2 es una decisión de modelado**, no una lectura literal: el
   BOE no ordena los dos preceptos. Está declarada como tal y probada en los dos ficheros; si un
   recongelado la invierte, hay que invertir la cadena y el esperado de dos casos, sin que cambie ningún
   importe.
2. **`GA-02`: la fracción es un dato del llamador.** El módulo ya no inventa el 99 % entero, pero quien
   llame con `1` por comodidad reproducirá el defecto anterior. La única defensa es el contrato escrito y
   la frontera `0` / intermedia / `1` de los tests.
3. **`GA-04` sigue denegando reducciones por debajo de 4.000 euros sin escritura** mientras H-11 no se
   cierre: es el riesgo de importe más alto de esta tanda.
4. **`MD-01` no se cierra «porque los tests pasan»**: pasan 33 casos en los cuatro backends y el recálculo
   independiente de sus 63 aserciones da 0 discrepancias, pero el modelo contiene una decisión que el BOE
   no respalda y una nota que se contradice con siete de sus propios casos.
5. **Ninguna cifra está contrastada con la AEAT** y ninguna lo estará desde aquí: el cierre es técnico
   (texto, contratos, aritmética, cuatro backends), no de exactitud fiscal acreditada.
6. **CI sigue bloqueado.** `check_repo`, `check_contracts`, `check_boundaries`, `collect_reports
   --strict`, `typecheck` y los cuatro backends se han ejecutado en local; **no hay verde de GitHub
   Actions** y no se declara.

## 7. Reproducibilidad

```bash
WT=/home/pablo/.t3/worktrees/quod/coverage-next-isd-next--460733cf6bc35a09
cd "$WT"

python3 scripts/check_repo.py
python3 scripts/check_contracts.py
python3 scripts/check_boundaries.py
python3 scripts/collect_reports.py --strict

LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk typecheck

for b in interpret ocaml python c; do
  LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh \
    clerk test --backend "$b" --color=never \
      src/isd/tests/test_isd_donation_taxpayer.catala_en.md \
      src/isd/tests/test_isd_donation_taxpayer_oracle.catala_en.md \
      src/ccaa/tests/test_galicia_isd_home_and_family_business_reductions.catala_en.md \
      src/ccaa/tests/test_galicia_isd_home_and_family_business_reductions_oracle.catala_en.md
  LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh \
    clerk test --backend "$b" --color=never \
      src/ccaa/tests/test_galicia_isd_donation_reduction_rules{,_oracle}.catala_en.md \
      src/ccaa/tests/test_galicia_isd_agrarian_and_forest_reductions{,_oracle}.catala_en.md \
      src/ccaa/tests/test_galicia_isd_new_business_and_fire_reductions{,_oracle}.catala_en.md
done

for f in src/isd/2026/isd_donation_taxpayer.catala_en.md \
         src/ccaa/2026/galicia/galicia_isd_home_and_family_business_reductions.catala_en.md \
         src/ccaa/2026/galicia/galicia_isd_donation_reduction_rules.catala_en.md; do
  python3 scripts/check_legal_text.py --file "$f"
done
```

La comprobación de la huella congelada, tal como la hace `check_repo.py`:

```python
import json, hashlib
d = json.load(open('docs/wave5_backlog/isd_donaciones.json'))
for t in d['tickets']:
    assert hashlib.sha256(t['catala_metadata'].encode()).hexdigest() == t['catala_metadata_sha256']
```

## 8. Siguiente

1. `W5-ISD-GA-04`: frase del Planner sobre la letra f) y una línea del Coder que no exija el documento
   público por debajo de 4.000 euros; después, los casos del Oracle que hoy quedan sin aseverar.
2. `W5-ISD-02` y `W5-ISD-GA-02`: auditoría independiente del contrato nuevo (la firma el Auditor con sus
   propias cifras, no el Coder) y, si sale limpia, `auditado`.
3. `W5-ISD-MD-01`: recongelado de la tanda madrileña con la prelación 26.1/26.2, el dominio del
   acogimiento y el sentido de `assimilation_applied`; cerrar MD-02 a MD-05 antes de dar la cadena por
   buena.
4. Ningún módulo pasa a `validado_aeat` sin casos del Manual Práctico o de Renta WEB Open.
