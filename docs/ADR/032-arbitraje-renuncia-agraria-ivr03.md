# ADR-032: la renuncia al régimen agrario no es una causa de exclusión — el alcance de la regla del ADR 027 §3.5.2 y las dos dudas menores del cierre del Oracle de `W4-IVR-03`

- **Fecha:** 2026-12-14
- **Estado:** Aceptado (el Planner de la Oleada 4C actúa como árbitro; cierra la duda con `needs_adr` —severidad
  `media`— del cierre del Oracle de `W4-IVR-03` y, con ella, las dos dudas menores de ese mismo cierre. **No
  reabre el ADR 027** —cuyo §3.5.2 acota— ni el contrato de ningún otro ticket)
- **Ámbito:** LIVA 37/1992 arts. 124.uno (párrafo primero y párrafo segundo), 124.dos, 124.tres, 124.cuatro, 125,
  126 y 127; RIVA 1624/1992 arts. 43.uno y 43.dos, con la remisión de este último a los arts. 33 y 35 (la forma y
  los plazos de la renuncia, dato del llamador). **Enmienda solo los comentarios** de la `catala-metadata` de
  `W4-IVR-03` (`Iva_agriculture_scope`) y **ninguna interfaz**: no se añade ni se quita un solo `input`, `output`
  o constructor ni cambia el tipo de ningún campo
- **Fuentes:**
  - LIVA (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIVA_37_1992`: `BOE-A-1992-28740`, commit
    `0867881142a53c353d9a33b19995bfa3eec1d349`, SHA-256
    `3bdbda4a0303edf10f8a9c4d5d6288fafacbe1deeef64412e1995d7bfc7b3b10`, 985.119 bytes. Todas las citas de la
    LIVA están comprobadas contra `sources/liva_37_1992/2026/BOE-A-1992-28740.md` y se dan por línea (`:NNNN`).
  - RIVA (`legalize-es`) fijado en el mismo `MANIFEST` como `RIVA_1624_1992`: `BOE-A-1992-28925`, commit
    `4e90a689cede4a4fd9acced448678cc731698503`, SHA-256
    `169fb7ce1ed9a621dd5633f6496075ea297e7830618b97db16355ea5b55b443f`, 614.099 bytes. Las citas del RIVA
    están comprobadas contra `sources/liva_37_1992/2026/BOE-A-1992-28925.md` y se dan igualmente por línea.
  - `docs/ADR/003-convenciones-de-modelado.md`: §3.a (las comparaciones con porcentajes se hacen en `decimal`),
    §3.b (importes legales en `money`), §4.1 (el suelo `$0` solo donde la ley lo dice) y §4.4 (las precondiciones
    son del llamador y se documentan).
  - `docs/ADR/015-dudas-planner-iva-regimenes.md`: la congelación de los nueve módulos de la oleada; §4 (la Orden
    de índices y módulos es dato del llamador), §9 y §10 (el devengo diferido y el alcance de los artículos
    modelados parcialmente). Para la renuncia: los plazos y la forma reglamentarios (RIVA 33 y 35) son del
    llamador.
  - `docs/ADR/027-arbitraje-iva-regimenes.md` §1.2 (la clase neutra del art. 126.dos), §3.2 (la renuncia como
    falta de opción en el criterio de caja) y §3.5.2 (la comprobación del Auditor que este ADR acota).
  - `docs/ADR/030-arbitraje-lsc.md` §0.4 y §8: el método ya aceptado en la suite —recongelar solo comentarios,
    dejar la interfaz intacta y registrar la huella anterior y la nueva en una tabla—.
  - El cierre del Oracle de `W4-IVR-03` de la rama `wave-2c/W4-IVR-03/oracle`, leído con `git show` sin hacer
    *checkout* (`AGENTS.md` §5.2), el fragmento congelado `docs/wave4_backlog/iva_regimenes.json`, el cierre del
    Planner del ticket y el texto fijado. **El árbitro no ha abierto la implementación del Coder ni sus tests**:
    no hacen falta para decidir esta duda, que es de lectura del precepto.
  - `src/iva/tests/test_iva_simplified_scope_oracle.catala_en.md` §0.3 y §1: el precedente del régimen hermano
    (art. 122.uno) que ya vive en `main` y que el Auditor aprobó sin escribir la lista.

## Contexto

El ADR 027 cerró cinco escaladas de la misma oleada. Cerrada `W4-IVR-03` por su §1, el Oracle volvió a escalar
—esta vez por el otro extremo del mismo artículo— una pregunta que el ADR 027 no se hizo: **la renuncia al propio
régimen agrario no tiene variante en la enumeración congelada**, de modo que el par de salidas
`applicable = false` / `exclusion_causes = []` es la única descripción posible del supuesto y, a la vez, la que el
§3.5.2 de ese ADR prohíbe al Auditor de otro ticket. La duda no es de cálculo: es de alcance de una regla.

| Duda del cierre del Oracle | Severidad | `needs_adr` | ¿Qué la dispara? |
| :--- | :--- | :---: | :--- |
| Renuncia al régimen con `applicable = false` y `exclusion_causes = []` | `media` | **sí** | El ADR 027 §3.5.2 exige que `applicable = false` nunca se publique con la lista vacía; aplicado a `W4-IVR-03`, este ticket sería la excepción y nadie ha decidido si la regla es general |
| `holds_an_agricultural_forestry_livestock_or_fishing_exploitation = false` deja `applicable = false` sin causa | `media` | no | La spec no fija si es el ámbito del artículo (que el `scope` evalúa) o una precondición del llamador (ADR 003 §4.4), y entonces `applicable` valdría `true` |
| El 20 por 100 del art. 127.dos con un volumen total de `$0.00` | `baja` | no | El texto no dice nada de un volumen nulo o negativo; una implementación que dividiera por el volumen necesitaría un blindaje que ninguna entrada declara |

**Método.** El árbitro ha leído el cierre del rol que escala y el texto fijado, y ha decidido desde el texto —con
la ley y con el reglamento en la mano—, sin abrir el módulo del Coder y sin recongelar nada que la decisión no
toque: el contrato de `W4-IVR-03` queda **igual** y lo único que cambia en el fragmento son comentarios y `notes`.
La consecuencia práctica es que ningún agente tiene que rehacer su fichero y que el cruce de las dos ramas no
cambia de resultado por este ADR.

## 1. La pregunta y el texto fijado

### 1.1. Lo que dicen la ley y el reglamento, literalmente

> «Uno. El régimen especial de la agricultura, ganadería y pesca será de aplicación a los titulares de
> explotaciones agrícolas, forestales, ganaderas o pesqueras en quienes concurran los requisitos señalados en este
> Capítulo, **salvo que renuncien a él** en los términos que reglamentariamente se establezcan.» (`:4971`)

> «No se considerarán titulares de explotaciones agrícolas, forestales, ganaderas o pesqueras a efectos de este
> régimen especial: a) Los propietarios de fincas o explotaciones que las cedan en arrendamiento o en aparcería o
> que de cualquier otra forma cedan su explotación […]. b) Los que realicen explotaciones ganaderas en régimen de
> ganadería integrada.» (`:4973`, `:4975`, `:4977`)

> «Dos. **Quedarán excluidos** del régimen especial de la agricultura, ganadería y pesca: 1.º Las sociedades
> mercantiles. 2.º Las sociedades cooperativas y las sociedades agrarias de transformación. 3.º Los empresarios o
> profesionales cuyo volumen de operaciones durante el año inmediatamente anterior hubiese excedido del importe que
> se determine reglamentariamente. 4.º […] 5.º […] 6.º […]» (`:4979`)

> «Tres. Los empresarios o profesionales que, habiendo quedado excluidos de este régimen especial por haber
> superado los límites de volumen de operaciones o de adquisiciones o importaciones de bienes o servicios previstos
> en los números 3.º y 6.º del apartado dos anterior, no superen dichos límites en años sucesivos, quedarán
> sometidos al régimen especial de la agricultura, ganadería y pesca, **salvo que renuncien al mismo**.» (`:5003`)

> «Cuatro. **La renuncia** al régimen especial de la agricultura, ganadería y pesca tendrá efecto para un período
> mínimo de tres años, en las condiciones que reglamentariamente se establezcan.» (`:5005`)

Y el reglamento, que es el que desarrolla el mismo artículo, separa las dos cosas en dos apartados distintos:

> «1\. El régimen especial de la agricultura, ganadería y pesca será de aplicación a los titulares de explotaciones
> agrícolas, forestales, ganaderas o pesqueras en quienes concurran los requisitos señalados en la Ley del Impuesto
> y en este reglamento, **siempre que no hayan renunciado a él** conforme a lo previsto en el artículo 33 de este
> último.» (`:1952`)

> «2\. **Quedarán excluidos** del régimen especial de la agricultura, ganadería y pesca: a) Los sujetos pasivos que
> superen, para el conjunto de las operaciones relativas a las actividades comprendidas en aquél, un importe de
> 250.000 euros […]. b) […] c) Los sujetos pasivos que hayan superado en el año inmediato anterior el importe de
> 150.000 euros anuales […]» (`:1954`, `:1956`, `:1958`, `:1960`)

### 1.2. Las dos instituciones que el precepto separa dos veces

La renuncia y la exclusión no son la misma cosa, y el texto lo dice en la gramática y en la estructura:

1. **El verbo «excluir» tiene un solo domicilio.** La ley lo usa para abrir la lista cerrada del art. 124.dos
   («Quedarán excluidos») y para nombrar, en el art. 124.tres, a quien ya quedó fuera por esa lista («habiendo
   quedado excluidos»). Para la renuncia usa siempre otra fórmula: «**salvo que renuncien** a él» (`:4971`),
   «**salvo que renuncien** al mismo» (`:5003`). La renuncia es una excepción a la regla de aplicación, no un
   supuesto de la lista de exclusiones.
2. **El reglamento lo repite en dos apartados.** El art. 43.uno pone la renuncia como condición de la aplicación
   —«siempre que no hayan renunciado a él»— y el art. 43.dos abre con «Quedarán excluidos» la lista que el
   fragmento transcribe en `IvaAgricultureExclusionCause`. Si la renuncia hubiera sido una exclusión, el reglamento
   la habría puesto en el apartado dos, junto al volumen de operaciones, y no en el uno.
3. **La renuncia tiene su propia consecuencia, que ninguna causa de exclusión tiene.** El art. 124.cuatro le fija
   un efecto temporal —«tendrá efecto para un período mínimo de tres años»— y remite la forma y los plazos al
   reglamento (RIVA 33 y 35), que el ADR 015 ya declaró dato del llamador. Una causa de exclusión del art. 124.dos
   no tiene plazo: se constata y produce su efecto.

## 2. Decisión

### 2.1. `W4-IVR-03`: la renuncia deja `exclusion_causes` = [], `excluded` = false y `applicable` = false

Cuando el titular renuncia al régimen, el módulo publica **la lista vacía** y el régimen no se aplica:

| Salida | Valor con renuncia | Por qué |
| :--- | :--- | :--- |
| `exclusion_causes` | `[]` | Ninguna causa del art. 124.dos ni del art. 124.uno, párrafo segundo, concurre: la renuncia no está en ninguna de las dos listas |
| `excluded` | `false` | `excluded` significa «concurre alguna causa de la enumeración», no «no aplicable» (§2.3) |
| `applicable` | `false` | Art. 124.uno, párrafo primero: «salvo que renuncien a él»; art. 43.uno RIVA: «siempre que no hayan renunciado a él» |
| `reentry_after_limits_not_exceeded` | `false` | Art. 124.tres: la reentrada de quien dejó de superar los límites decae «salvo que renuncie al mismo» |

**No se añade una variante a `IvaAgricultureExclusionCause`.** La enumeración transcribe dos listas cerradas —el
art. 124.uno, párrafo segundo, y el art. 124.dos con su desarrollo en el art. 43.dos RIVA—, y una décima variante
metida ahí dentro afirmaría dos cosas que el texto no dice: que la renuncia excluye (cuando el precepto la nombra
como excepción de la aplicación) y que pertenece al elenco del apartado dos (cuando el reglamento la coloca en el
apartado uno). Además, el escenario de las nueve causas que el Oracle fija para probar el orden de la lista dejaría
de ser el elenco completo, y el orden congelado —que es el de la enumeración— tendría un miembro que no procede de
los artículos que lo ordenan.

**Lo que sí se escribe, y donde se ve.** El contrato tiene una salida que el régimen hermano no tiene (`excluded`),
y esa salida es justamente la que permite decir la verdad completa sin forzar la lista: `excluded = false` afirma
«no concurre ninguna causa de exclusión» y `applicable = false` afirma «el régimen no se aplica», que es lo que el
art. 124.uno manda cuando el titular renuncia. Las dos salidas no se contradicen: describen dos planos que el
precepto separa.

### 2.2. Por qué el ADR 027 §3.5.2 no es una regla general de la suite

El ADR 027 §3.5.2 le pide al Auditor de `W4-IVR-08` que compruebe «que `applicable = false` nunca se publica con
la lista vacía». Esa frase es correcta **para ese ticket**, y solo para ese:

1. **Allí la enumeración sí tiene la variante del género.** `IvaCashBasisExclusionCause` contiene
   `NoOptionForTheRegime`, un constructor que nombra «no hay opción vigente» y que la renuncia del art. 163
   undecies llena por definición (ADR 027 §3.2). La regla no creó una causa: la leyó de un vocabulario que ya la
   tenía. En `W4-IVR-03` no existe ese constructor y crearlo sería una variante nueva, con las consecuencias del
   §2.1.
2. **Allí el `scope` no publica un plano separado.** `IvaCashBasisApplicability` devuelve `exclusion_causes` y
   `applicable` y nada más, de modo que la lista es el único sitio donde el `false` puede explicarse.
   `IvaAgricultureApplicability` devuelve además `excluded`, que es exactamente ese plano.
3. **Como regla general, la frase es falsa en el repositorio.** `Iva_simplified_scope` —el régimen hermano, mismo
   libro, misma estructura de artículo (`:4865` y `:4867`)— publica `applicable = false` con `exclusion_causes =
   []` para la renuncia del art. 122.uno, y su fichero del Oracle, ya aprobado en `main`, lo dice en su §0.3 con
   estas palabras: «La renuncia no es una causa de exclusión. La enumeración `IvaSimplifiedExclusionCause` tiene
   siete constructores y ninguno recoge la renuncia; […] Un escenario con renuncia espera `exclusion_causes = []` y
   `applicable = false`». Y su §1 extiende la misma lectura al ámbito del artículo. Si el §3.5.2 fuera general,
   `W4-IVR-01` estaría mal desde el día en que se aprobó, y este ADR tendría que reabrirlo, que es justo lo que no
   toca.
4. **Aplicada al ámbito, la regla no tiene salida.** La segunda duda de este mismo cierre demuestra el absurdo: si
   «la lista nunca puede estar vacía cuando `applicable` es `false`», el caso en que el sujeto no es titular de una
   explotación —ámbito del art. 124.uno, párrafo primero— exigiría también una causa, y el precepto no nombra
   ninguna. La lista no explica el `false` por sí sola; lo explica junto con el hecho que el propio contrato
   recibe.

**El alcance, escrito para que no se reabra:** el §3.5.2 del ADR 027 es la comprobación del Auditor de
`W4-IVR-08`, no un invariante de la oleada. Donde la enumeración tenga una variante del género y el `scope` no
publique otro plano, la comprobación se lee tal cual; donde no la tenga y el `scope` publique `excluded`, la
comprobación es la del §2.3.

### 2.3. La regla que sí es general (y lo que el Auditor de `W4-IVR-03` comprueba)

Lo que vale para toda la suite es esto, y es lo que el §0.3 del ADR 030 hizo con la frase del suelo `$0`:

1. **`exclusion_causes` contiene exclusivamente las causas de exclusión del artículo que la enumeración
   transcribe.** Ni opciones, ni ámbitos, ni hechos que el texto coloque fuera de esas listas. Es una regla de
   vocabulario: la lista no miente ni por exceso (metiendo en ella la renuncia) ni por defecto (omitiendo una causa
   del art. 124.dos).
2. **Toda salida `applicable = false` está explicada**, y la explicación puede estar en la lista o fuera de ella:
   en el ámbito del artículo (`holds_an_agricultural_forestry_livestock_or_fishing_exploitation`) o en la opción del
   titular (`renounced_the_agriculture_regime`), que son entradas del contrato y no circunstancias ocultas. Quien
   consume el `scope` tiene las tres piezas: la lista, el ámbito y su propia renuncia.
3. **`excluded` es «concurre alguna causa», no «no aplicable».** Se lee del participio del art. 124.dos y del art.
   43.dos RIVA —«Quedarán excluidos …»— y es lo que permite que `excluded = false` y `applicable = false` convivan
   sin contradicción. Un `excluded` que copiara `not applicable` haría que la renuncia «excluyera», que es
   precisamente lo que el precepto no dice.

### 2.4. Primera duda menor de `W4-IVR-03`: el ámbito del art. 124.uno lo evalúa el módulo

`holds_an_agricultural_forestry_livestock_or_fishing_exploitation` es una entrada y el `scope` la evalúa: con
`false`, `applicable` vale `false` y la lista queda vacía. No es una precondición del llamador.

**Fundamento.** (i) El art. 124.uno delimita el sujeto de la regla en su propia oración condicional —«será de
aplicación a los titulares de explotaciones … en quienes concurran los requisitos señalados en este Capítulo»—, y
el art. 43.uno RIVA repite la delimitación; una precondición es lo que el texto **no** nombra y el módulo no puede
comprobar (ADR 003 §4.4), y aquí el texto nombra el hecho. (ii) El contrato ya lo declara `input` y no `context`,
que es la forma que la suite reserva a los datos de contorno. (iii) El precedente del régimen hermano está aprobado
y dice lo mismo: en `Iva_simplified_scope`, los tres escenarios del ámbito esperan `exclusion_causes = []` con
`applicable = false` porque «la inaplicación viene del propio ámbito y no del art. 122.dos». (iv) La lectura
contraria dejaría el `scope` sin poder responder `false` a quien no es titular, y ese es el primer caso del
artículo.

### 2.5. Segunda duda menor de `W4-IVR-03`: el 20 por 100 con volumen `$0.00`, sin divisor

El art. 127.dos se compara **multiplicando**, en `decimal`: `servicios > volumen * 20 %`. Con un volumen total de
`$0.00`, cualquier importe positivo de servicios accesorios excede y queda fuera; con `$0.00` de servicios, no
excede. El módulo **no divide** por el volumen, así que `zero_divisor_fields` sigue vacío y no hay divisor que
blindar.

**Fundamento.** (i) El texto dice «excediera del 20 por 100 del volumen total de operaciones» (`:5051`): el sujeto
de la comparación es el importe de los servicios y el término de comparación es un porcentaje del volumen, que se
obtiene multiplicando. (ii) La regla de redondeo único (ADR 003 §3.a) ya fija la comparación en `decimal` y prohíbe
el producto `money × decimal`, que es la forma en que esta frontera se desplazaría un céntimo. (iii) Un volumen
nulo o negativo es un caso de dominio —el llamador puede entregar el volumen de una explotación sin operaciones— y
la respuesta aritmética es la única que el texto permite: no hay umbral que comparar contra un cero del que no se
puede predicar exceso.

### 2.6. Quién tenía razón

**El Oracle**, al escalar: la spec congelada no fijaba la lectura y el ADR 027 §3.5.2, leído como regla general,
convertía este ticket en su excepción silenciosa. La duda tenía `needs_adr` y lo tenía bien. Lo que el ADR decide
es que la lectura que el Oracle ya había aseverado —lista vacía, `excluded` falso, `applicable` falso— es la
correcta, y que el §3.5.2 no la prohibía porque nunca fue general. Las otras dos dudas no bloqueaban el cierre y
quedan decididas aquí para que el Auditor no tenga que elegir entre dos lecturas.

## 3. Guía ciega por rol para `W4-IVR-03`

Lo que sigue se puede aplicar sin ver el trabajo del otro rol: cada uno recibe lo que necesita para su fichero y
nada del contrario.

### 3.1. Indicaciones al Coder de `W4-IVR-03`

1. **No cambies la interfaz.** La `catala-metadata` nueva del ticket es la misma que ya tienes, con tres frases de
   comentario más que citan este ADR: misma enumeración de nueve constructores, mismas entradas, mismas salidas.
2. `exclusion_causes` no menciona la renuncia: `renounced_the_agriculture_regime` no añade ningún constructor a la
   lista. Si hoy lo añade, quítalo; la lista queda `[]` y el `false` de `applicable` lo explica la entrada.
3. `excluded` significa «concurre alguna causa de la enumeración» y se calcula sobre la lista, no sobre
   `applicable`. Con renuncia, `excluded` es `false`; con renuncia y una causa del art. 124.dos, la lista lleva la
   causa y `excluded` es `true`.
4. `applicable` conserva su composición actual: el ámbito, la renuncia y la exclusión, con la reentrada del art.
   124.tres tal como está. Este ADR no cambia ninguna fórmula, solo el contenido de la lista y el sentido de
   `excluded`.
5. El 20 por 100 del art. 127.dos se compara en `decimal` multiplicando el volumen —`servicios > volumen * 20 %`—,
   **nunca dividiendo** por el volumen: un volumen de `$0.00` con servicios positivos excede y no hay divisor que
   proteger.
6. Revisa tus propios casos de renuncia: esperan `exclusion_causes = []`, `excluded = false` y `applicable =
   false`. Si alguno espera una causa, es el caso el que está mal, no la spec.
7. No añadas salidas ni entradas: el ámbito del art. 125 se lee en `activity_included_in_the_regime` y el del art.
   124.uno, en `applicable`.

### 3.2. Indicaciones al Oracle de `W4-IVR-03`

1. **Tus tres valores esperados de la renuncia son los correctos** y ya están escritos: `exclusion_causes = []`,
   `excluded = false`, `applicable = false`. **No cambies ninguna cifra** ni reescribas los escenarios por este ADR.
2. La regla del ADR 027 §3.5.2 no se aplica a este ticket: tu escenario de renuncia no contradice ningún ADR,
   porque allí la enumeración del criterio de caja tiene la variante `NoOptionForTheRegime` y aquí la lista del
   art. 124.dos no la tiene. Cierra la duda con esta cita.
3. Tu escenario del ámbito —`holds_an_agricultural_forestry_livestock_or_fishing_exploitation = false` con la
   lista vacía— es la lectura correcta (§2.4): el módulo lo evalúa y `applicable` cae a `false`. Puedes aseverar
   también `excluded = false` en él.
4. El escenario del volumen total de `$0.00` es correcto tal como lo fijaste, incluido el caso de `$0.01` de
   servicios accesorios, que excede. `zero_divisor_fields` sigue vacío: no hay división.
5. El escenario de las nueve causas y su orden no cambia. Si quieres añadir cobertura, la que falta es la renuncia
   **junto con** una causa del art. 124.dos: `exclusion_causes = [OperationsVolumeExceeded]`, `excluded = true`,
   `applicable = false` — la lista publica la causa y la renuncia no la desplaza.
6. Si en algún escenario tuyo `applicable` y `excluded` se movían juntos, sepáralos: `excluded` describe la lista,
   no la aplicación del régimen.

### 3.3. Indicaciones al Auditor de `W4-IVR-03`

1. **Sustituye la comprobación del ADR 027 §3.5.2 por la del §2.3 de este ADR.** En este ticket, `applicable =
   false` con la lista vacía es correcto en dos supuestos y solo en dos: cuando el sujeto no es titular de una
   explotación (ámbito del art. 124.uno) y cuando ha renunciado (art. 124.uno in fine y 124.cuatro). En cualquier
   otro supuesto, el `false` sin causa es un hallazgo.
2. Verifica que `exclusion_causes` solo contiene causas de las dos listas del art. 124.uno, párrafo segundo, y del
   art. 124.dos, y que la renuncia no está en ella (no la has de encontrar: el constructor no existe, y su
   inexistencia es la decisión).
3. Verifica que `excluded` es verdadero exactamente cuando la lista no está vacía, y falso en los dos supuestos del
   punto 1. Si `excluded` copiara `not applicable`, la renuncia «excluiría» y el módulo diría lo contrario del
   art. 124.dos.
4. Verifica la renuncia con causa: la lista publica la causa, `excluded` es `true` y `applicable` es `false`; la
   renuncia no borra la causa ni la causa borra la renuncia.
5. Verifica que el 20 por 100 del art. 127.dos se compara en `decimal` multiplicando el volumen, que el 20 por
   ciento exacto no excluye («excediera», `:5051`) y que **no hay ninguna división** por el volumen: con `$0.00` el
   caso es aritmético y no necesita blindaje.
6. Verifica que la renuncia no se ha modelado con una condición negativa artificial en la regla general
   (`AGENTS.md` §1.2): es una entrada del llamador que el módulo lee, no un `not` que silencie un conflicto.

## 4. `W4-IVR-03`: ninguna decisión de este ADR cambia la interfaz congelada

Ni un campo nuevo, ni una variante de enumeración, ni un cambio de tipo. La razón es verificable y no una
preferencia: `scripts/check_contracts.py` compara los `consumes`/`produces` de cada ticket con el bloque
```` ```catala-metadata ```` del módulo que ya vive en `src/`, de modo que una variante nueva en el fragmento dejaría
el repositorio en rojo hasta que el Coder la escribiera, y `AGENTS.md` §5.8 impide al Planner tocar `src/`. **Lo
único que cambia en la spec son comentarios y `notes`**, que es justo lo que `check_repo.py` no compara con `src/`
(ADR 025 §5 y ADR 030 §0.4). La recongelación es real —cambia el SHA-256 del ticket y el de la unión de los nueve—
y está registrada en §5.

## 5. Registro de la recongelación de `W4-IVR-03`

El bloque nuevo está en `docs/wave4_backlog/iva_regimenes.json`; su texto es el anterior **más las frases de
comentario que citan este ADR**, sin una sola línea de declaración nueva, borrada o cambiada de tipo. Las huellas
son SHA-256 del texto exacto del bloque, como las calcula `scripts/check_repo.py`
(`backlog_fragments.digest`).

| Objeto | Huella anterior | Huella nueva |
| :--- | :--- | :--- |
| `W4-IVR-03` (`Iva_agriculture_scope`) | `eae38fb848bb695391f5b374d0a82009a030686e74896888b01d4fede57a765c` | `f3919189805b40ae3fd5e89e2a31519a80d1fa61c5a6aff92f0e98cddaf18546` |
| `planner_freeze.catala_metadata` (unión de los nueve) | `77ad48ffa26cbe21a63c3a7b2de72801a4945d16a7bd77b0839fa1a024de80b6` | `3b3ff10fdf98b8f7b1516af61bf8a70de0d01bbbd79cede83ef7a419a235a1f3` |

**Qué dice el comentario nuevo.** (i) En la enumeración `IvaAgricultureExclusionCause`: que la renuncia al propio
régimen no tiene variante porque no excluye, y que se lee en `applicable` con la lista vacía. (ii) En el `scope`
`IvaAgricultureApplicability`: que `excluded` es «concurre alguna causa de la enumeración» y no «no aplicable», de
modo que la renuncia y el ámbito publican `applicable = false` con la lista vacía y `excluded = false`. (iii) En el
`scope` `IvaAgricultureObjectiveScope`: que el 20 por 100 del art. 127.dos se compara en `decimal` multiplicando el
volumen, sin dividir por él.

**Notas del fragmento.** Las `notes` del ticket ganan las tres frases de la decisión —la renuncia fuera de la
lista, el ámbito que el módulo evalúa y el 20 por 100 sin divisor— para que el siguiente lector no tenga que
reconstruirlas.

**Comprobación.** `python3 scripts/check_repo.py` recalcula las dos huellas y termina en verde, y
`python3 scripts/check_contracts.py` también, porque la interfaz no ha cambiado (§4). El bloque nuevo y la unión de
los nueve se han pasado además por `catala typecheck -I src/core` (Catala 1.3.2) como ficheros temporales fuera del
repositorio, dentro de una valla ```` ```catala-metadata ````. La comprobación no es un verde en vacío: el mismo
comando con un tipo inventado falla con «Unknown built-in type».

**A quién se relanza.** A nadie por el contrato: la decisión confirma lo que el Oracle ya aseveraba y no cambia
ninguna fórmula. Si el Coder hubiera leído `excluded` como «no aplicable», el cruce ciego lo destapa y el hallazgo
vuelve a su rama —es un defecto de implementación, no de spec—; el Auditor no puede cerrar ese caso con este ADR.

## 6. Dudas del mismo lote que este ADR no reabre

- **`W4-IVR-08`, la renuncia como `NoOptionForTheRegime`** (ADR 027 §3.2): sigue como está. Este ADR acota el
  alcance de la comprobación de su Auditor, no la decisión, que se apoya en una variante que esa enumeración sí
  tiene.
- **`W4-IVR-01`, el mismo par de salidas del régimen simplificado**: no se toca. Su lectura —la renuncia y el
  ámbito publican la lista vacía— es el precedente en que se apoya esta decisión y su cierre está aprobado.
- **`W4-IVR-03`, la disposición transitoria decimotercera de la LIVA** (ADR 027, «Dudas del mismo lote»): sigue
  fuera, con el importe del cuerpo del artículo y su frontera ya congelada.
- **`W4-IVR-03`, el orden de `exclusion_causes`** (ADR 027): sin cambio; es el de la enumeración congelada y la
  renuncia no entra en él.
- **`W4-IVR-03`, `activity_started_in_the_prior_year`** (ADR 015 §3): sin efecto observable; la elevación al año la
  hace el llamador y el aviso «Unused variable» de `clerk typecheck` no es error.
- **`W4-IVR-03`, la cuarta variante del art. 126.dos** (ADR 027 §1.2): sigue valiendo `false` y no el test del
  art. 127, que se publica aparte en `accessory_services_included`.

## 7. Consecuencias

1. **El contrato de `W4-IVR-03` no cambia.** Se recongelan solo sus comentarios y sus `notes`; la interfaz que el
   Coder y el Oracle recibieron es la misma, y el cruce de las dos ramas no cambia de resultado por este ADR.
2. **Una regla del ADR 027 queda acotada.** «`applicable = false` nunca con la lista vacía» deja de leerse como
   invariante de la suite y pasa a ser lo que fue: la comprobación del Auditor de `W4-IVR-08`, donde la
   enumeración tiene la variante del género y el `scope` no publica otro plano. La regla general —la lista solo
   contiene causas, y el `false` se explica por ella o por el ámbito y la opción que el contrato recibe— queda
   escrita en §2.3.
3. **`excluded` tiene sentido fijado.** «Concurre alguna causa de la enumeración», no «no aplicable». Es la pieza
   que permite que las tres salidas digan la verdad a la vez, y la que el Auditor comprueba sin abrir el módulo.
4. **Ningún fichero de `src/` se toca desde el Planner.** El módulo conserva dentro de su valla la metadata
   anterior hasta que el Coder pegue la nueva; `scripts/check_repo.py` no compara esos ficheros con el fragmento, y
   la huella nueva es la que viaja en su prompt.
5. **`sources/` no se toca:** ninguna redacción nueva y ninguna instantánea histórica; `MANIFEST.json` sigue igual.
6. **Glosario.** No hay términos nuevos: la decisión no estrena vocabulario, se apoya en el que la enumeración
   congelada ya tenía y en la salida `excluded` que el ticket ya declaraba. `docs/glossary_proposals/W4-IVR.md` no
   cambia.
7. **Riesgo asumido.** §2.4 (el ámbito lo evalúa el módulo) es una lectura y no texto literal, aunque el art.
   124.uno nombra el hecho y el precedente del régimen hermano la respalda. Si el Planner de una oleada posterior
   decide modelar los ámbitos como precondiciones del llamador, tendrá que hacerlo en los dos regímenes a la vez y
   enmendar este ADR.
