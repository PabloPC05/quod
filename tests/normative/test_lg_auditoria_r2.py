"""Tests de la segunda ronda de `scripts/lg_auditoria.py` (auditoría fuente ↔ Catala, línea LG19).

La primera ronda de `tests/normative/test_lg_auditoria.py` fija el contrato, las dos clases de
error, los indicios y las guardas contra el falso positivo. Esta segunda ronda fija las tres
familias de defecto que sobrevivieron a esa batería:

1. **Inmutabilidad de las entradas, también de las anidadas.** El evento que se entrega al llamador
   copia el `payload` en profundidad: mutar `payload.valores` de un evento no toca el hallazgo del
   que salió, ni otro evento, ni una auditoría posterior; `run()` no toca los eventos que ya había
   en la lista, y `auditar()` no muta la lista de rutas que recibe.
2. **Evidencia completa y ubicable.** Cada evidencia de un hallazgo es `ruta:línea: «fragmento»`,
   la línea existe en el fichero y el fragmento está escrito en ella. Eso incluye la cita que no
   resuelve a ninguna fuente fijada, la fila de tabla de una escala y el producto encadenado.
3. **Sin falsos respaldos.** Un `5%` no respalda un plazo de cinco años, un importe del BOE no se
   concilia con un porcentaje del código, una fecha sin respaldo no se tapa porque otra fecha del
   módulo sí lo esté, y una `exception` declarada al principio del scope cuenta como modelada.

El cuarto bloque es la contrapartida: todo lo que sigue siendo una duda se publica como `indicio`
con `review_required: true`, nunca como `error`.

Cada caso construye un repo mínimo de mentira (`sources/MANIFEST.json`, una fuente fijada y un
módulo) en un temporal: no se toca `sources/`, `src/` ni la red.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))

import lg_auditoria  # noqa: E402

COMMIT = "c" * 40
BOE_LIRPF = "BOE-A-2006-20764"
RUTA_MODULO = "src/lirpf/2026/demo.catala_en.md"

CABECERA = """---
title: "Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas"
identifier: "BOE-A-2006-20764"
---

# Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas
"""

# El importe está en la tercera línea del párrafo: la evidencia tiene que citar esa línea y no la
# primera del apartado.
ARTICULO_LIMITE = """
###### Artículo 58. Mínimo por descendientes.

1\\. El mínimo por descendientes será, por cada uno de ellos menor de veinticinco años o con
discapacidad cualquiera que sea su edad, siempre que conviva con el contribuyente y no supere los
8.000 euros de rentas anuales, excluidas las exentas.
"""

MODULO_LIMITE = f"""> Module Demo_descendants

# Ley 35/2006 (LIRPF) — Artículo 58. Mínimo por descendientes.

```catala
scope DemoDescendants:
  label cap_art_58_1
  definition descendants_allowance
  under condition non_exempt_annual_income < $8,000
  consequence equals $2,400
```
"""

ARTICULO_ESCALA = """
###### Artículo 63. Escala general del impuesto.

1\\. La escala general del impuesto es la siguiente:

| Base liquidable hasta euros | Cuota íntegra euros | Resto base liquidable hasta euros | Tipo aplicable porcentaje |
| ---: | ---: | ---: | ---: |
| 0,00 | 0,00 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
"""

MODULO_ESCALA = """> Module Demo_scale

# Ley 35/2006 (LIRPF) — Artículo 63. Escala general.

```catala
scope DemoScale:
  definition scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Absent -- applicable_rate: 16% }
  ]
```
"""

ARTICULO_PLAZO = """
###### Artículo 70. Plazo del régimen.

1\\. El régimen se aplicará durante los cinco períodos impositivos siguientes y la deducción será
de 2.000 euros.
"""

MODULO_PLAZO_TASA = """> Module Demo_term

# Ley 35/2006 (LIRPF) — Artículo 70. Plazo del régimen.

```catala
scope DemoTerm:
  definition deduction equals $2,000.00
  definition surcharge_rate equals 5%
```
"""

MODULO_PLAZO_IDENTIFICADOR = """> Module Demo_term

# Ley 35/2006 (LIRPF) — Artículo 70. Plazo del régimen.

```catala
scope DemoTerm:
  definition deduction equals $2,000.00
  label five_year_period_elapsed
  definition five_year_period_elapsed equals 5
```
"""

ARTICULO_FECHAS = """
###### Artículo 72. Fechas del régimen.

1\\. El régimen se aplicará desde el 1 de enero de 2026.
"""

MODULO_FECHAS = """> Module Demo_dates

# Ley 35/2006 (LIRPF) — Artículo 72. Fechas del régimen.

```catala
scope DemoDates:
  definition start_date equals |2026-01-01|
  definition end_date equals |2026-07-01|
```
"""

ARTICULO_CINCO = """
###### Artículo 71. Deducción de cinco euros.

1\\. La deducción será de 5 euros.
"""

MODULO_CINCO = """> Module Demo_deduction

# Ley 35/2006 (LIRPF) — Artículo 71. Deducción de cinco euros.

```catala
scope DemoDeduction:
  definition rate_reference equals 5%
```
"""

ARTICULO_SALVO = """
###### Artículo 58. Mínimo por descendientes.

1\\. El mínimo será de 2.400 euros siempre que no supere los 8.000 euros, salvo que el descendiente
no conviva con el contribuyente.
"""

# La `exception` va al principio del scope, antes de la primera línea con hechos: la región de
# código del artículo empieza en el hecho, no en el `scope`.
MODULO_SALVO_PRINCIPIO = """> Module Demo_exception

# Ley 35/2006 (LIRPF) — Artículo 58. Mínimo por descendientes.

```catala
scope DemoException:
  label allowance_art_58
  exception allowance_art_58
  definition descendants_allowance
  under condition non_exempt_annual_income <= $8,000
  consequence equals $2,400
```
"""

MODULO_SALVO_OTRO_SCOPE = """> Module Demo_exception

# Ley 35/2006 (LIRPF) — Artículo 58. Mínimo por descendientes.

```catala
scope DemoException:
  definition descendants_allowance
  under condition non_exempt_annual_income <= $8,000
  consequence equals $2,400
```

###### Artículo 59. Otro precepto, que la fuente del fixture no fija.

```catala
scope DemoOther:
  label other_art_59
  exception other_art_59
  definition other_amount equals $300.00
```
"""

MODULO_REDONDEO = MODULO_LIMITE.replace(
    "consequence equals $2,400",
    "consequence equals $2,400.00 * cohabitation_share * 85%",
)

MODULO_CITA_SIN_FUENTE = """> Module Demo_other_law

# Ley 1/1999, de 5 de enero — Artículo 4. Supuesto no fijado.

```catala
scope DemoOtherLaw:
  definition amount equals $1,000.00
```
"""


class Fixture:
    """Repo mínimo de mentira con un manifiesto, una fuente y los módulos que se le pidan."""

    def __init__(self, raiz: Path) -> None:
        self.raiz = raiz
        self.escribir(
            "sources/MANIFEST.json",
            json.dumps(
                {
                    "source_repo": "https://github.com/legalize-dev/legalize-es",
                    "pinned_commit": COMMIT,
                    "norms": [
                        {
                            "id": "LIRPF_35_2006",
                            "boe_id": BOE_LIRPF,
                            "tax_year": 2026,
                            "local_path": f"sources/lirpf_35_2006/2026/{BOE_LIRPF}.md",
                            "commit": COMMIT,
                        }
                    ],
                },
                ensure_ascii=False,
            ),
        )

    def escribir(self, ruta: str, contenido: str) -> Path:
        destino = self.raiz / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(contenido, encoding="utf-8")
        return destino

    def fuente(self, *articulos: str) -> None:
        self.escribir(
            f"sources/lirpf_35_2006/2026/{BOE_LIRPF}.md", CABECERA + "".join(articulos)
        )

    def modulo(self, contenido: str, ruta: str = RUTA_MODULO) -> None:
        self.escribir(ruta, contenido)

    def auditar(self) -> list[dict]:
        return lg_auditoria.auditar(self.raiz)

    def linea_de(self, ruta: str, aguja: str) -> int:
        """Línea (1-based) del fichero del fixture en la que está escrita la aguja."""
        for numero, linea in enumerate((self.raiz / ruta).read_text(encoding="utf-8").splitlines(), 1):
            if aguja in linea:
                return numero
        raise AssertionError(f"{aguja!r} no está en {ruta}")


class BaseR2(unittest.TestCase):
    def setUp(self) -> None:
        self._temporal = tempfile.TemporaryDirectory()
        self.fixture = Fixture(Path(self._temporal.name))

    def tearDown(self) -> None:
        self._temporal.cleanup()

    # -- utilidades ------------------------------------------------------
    def hallazgos(self, eventos: list[dict], clase: str | None = None) -> list[dict]:
        return [
            evento
            for evento in eventos
            if evento["payload"].get("tipo") == "hallazgo"
            and (clase is None or evento["payload"].get("clase") == clase)
        ]

    def hallazgo(self, eventos: list[dict], clase: str) -> dict:
        encontrados = self.hallazgos(eventos, clase)
        self.assertTrue(
            encontrados,
            f"no hay ningún hallazgo {clase}: "
            f"{[e['payload'].get('clase') for e in self.hallazgos(eventos)]}",
        )
        return encontrados[0]

    def cobertura(self, eventos: list[dict]) -> dict:
        coberturas = [
            evento for evento in eventos if evento["payload"].get("tipo") == "cobertura"
        ]
        self.assertTrue(coberturas)
        return coberturas[0]

    def clases(self, eventos: list[dict]) -> list[str]:
        return [evento["payload"].get("clase") for evento in self.hallazgos(eventos)]


PATRON_EVIDENCIA = re.compile(
    r"^(?P<ruta>[^:]+):(?P<linea>\d+): «(?P<fragmento>.*)»$", re.DOTALL
)


def normaliza(texto: str) -> str:
    """Compara como se lee: sin énfasis Markdown y sin espacios (cifras partidas, líneas unidas)."""
    return re.sub(r"\s+", "", texto.replace("**", "").replace("_", ""))


def contenedores(evento: dict) -> list[int]:
    """Identificadores de los dict/list anidados de un evento."""
    encontrados: list[int] = []

    def recorrer(valor: object) -> None:
        if isinstance(valor, dict):
            encontrados.append(id(valor))
            for hijo in valor.values():
                recorrer(hijo)
        elif isinstance(valor, list):
            encontrados.append(id(valor))
            for hijo in valor:
                recorrer(hijo)

    recorrer(evento)
    return encontrados


class TestInmutabilidad(BaseR2):
    """Las entradas no se mutan, ni por dentro."""

    def test_el_evento_no_comparte_el_payload_anidado_del_hallazgo(self) -> None:
        hallazgo = lg_auditoria.Hallazgo(
            clase="importe_divergente",
            severidad=lg_auditoria.INDICIO,
            modulo=RUTA_MODULO,
            linea_modulo=7,
            norma=None,
            article="58",
            evidencias=[f"{RUTA_MODULO}:7: «$2,400»"],
            payload={
                "tipo": "hallazgo",
                "valores": {"fuente": "2400", "catala": "2500", "unidad": "euros"},
                "detalle": "prueba",
            },
        )
        evento = lg_auditoria._evento(hallazgo)
        evento["payload"]["valores"]["fuente"] = "MANIPULADO"
        evento["evidence"].append("MANIPULADA")
        self.assertEqual(hallazgo.payload["valores"]["fuente"], "2400")
        self.assertEqual(hallazgo.evidencias, [f"{RUTA_MODULO}:7: «$2,400»"])

    def test_run_no_toca_los_eventos_previos_ni_sus_anidados(self) -> None:
        self.fixture.fuente(ARTICULO_LIMITE)
        self.fixture.modulo(MODULO_LIMITE)
        previo = {
            "kind": "otra_linea",
            "boe_id": None,
            "article": None,
            "tax_year": None,
            "source_commit": None,
            "evidence": ["x"],
            "review_required": False,
            "payload": {"valores": {"fuente": 1, "catala": [1, 2], "unidad": None}},
        }
        events: list[dict] = [previo]
        devueltos = lg_auditoria.run(self.fixture.raiz, events)
        self.assertIs(devueltos, events)
        self.assertIs(events[0], previo)
        self.assertEqual(
            previo["payload"]["valores"],
            {"fuente": 1, "catala": [1, 2], "unidad": None},
        )
        self.assertEqual(previo["evidence"], ["x"])
        self.assertGreater(len(events), 1)

    def test_mutar_un_evento_no_altera_la_siguiente_auditoria(self) -> None:
        self.fixture.fuente(ARTICULO_LIMITE)
        self.fixture.modulo(MODULO_LIMITE)
        antes = json.dumps(self.fixture.auditar(), sort_keys=True)
        eventos = self.fixture.auditar()
        eventos[0]["payload"]["valores"] = {"fuente": "MANIPULADO"}
        eventos[0]["evidence"].append("MANIPULADA")
        self.assertEqual(antes, json.dumps(self.fixture.auditar(), sort_keys=True))

    def test_los_eventos_de_una_auditoria_no_comparten_contenedores(self) -> None:
        self.fixture.fuente(ARTICULO_LIMITE, ARTICULO_ESCALA, ARTICULO_PLAZO)
        self.fixture.modulo(MODULO_LIMITE)
        self.fixture.modulo(MODULO_ESCALA, "src/lirpf/2026/escala.catala_en.md")
        self.fixture.modulo(MODULO_PLAZO_TASA, "src/lirpf/2026/plazo.catala_en.md")
        eventos = self.fixture.auditar()
        vistos: dict[int, int] = {}
        for indice, evento in enumerate(eventos):
            for ident in contenedores(evento):
                self.assertNotIn(
                    ident,
                    vistos,
                    f"el evento {indice} comparte un contenedor con el evento {vistos.get(ident)}",
                )
                vistos[ident] = indice

    def test_auditar_no_muta_la_lista_de_rutas(self) -> None:
        self.fixture.fuente(ARTICULO_LIMITE)
        self.fixture.modulo(MODULO_LIMITE)
        rutas = [self.fixture.raiz / RUTA_MODULO]
        copia = list(rutas)
        eventos = lg_auditoria.auditar(self.fixture.raiz, rutas)
        self.assertEqual(rutas, copia)
        self.assertTrue(eventos)


class TestDeterminismo(BaseR2):
    """Dos ejecuciones y dos semillas de hash producen el mismo JSON."""

    def test_el_json_es_el_mismo_con_otra_semilla_de_hash(self) -> None:
        self.fixture.fuente(ARTICULO_LIMITE, ARTICULO_ESCALA, ARTICULO_PLAZO, ARTICULO_FECHAS)
        self.fixture.modulo(MODULO_LIMITE)
        self.fixture.modulo(MODULO_ESCALA, "src/lirpf/2026/escala.catala_en.md")
        self.fixture.modulo(MODULO_PLAZO_TASA, "src/lirpf/2026/plazo.catala_en.md")
        self.fixture.modulo(MODULO_FECHAS, "src/lirpf/2026/fechas.catala_en.md")
        salidas = []
        for semilla in ("0", "1"):
            entorno = dict(os.environ, PYTHONHASHSEED=semilla)
            proceso = subprocess.run(
                [
                    sys.executable,
                    str(RAIZ / "scripts" / "lg_auditoria.py"),
                    "--root",
                    str(self.fixture.raiz),
                    "--json",
                    "--compact",
                    "--fail-on",
                    "none",
                ],
                env=entorno,
                capture_output=True,
                text=True,
                check=True,
                timeout=120,
            )
            salidas.append(proceso.stdout)
        self.assertEqual(salidas[0], salidas[1])
        self.assertTrue(json.loads(salidas[0]))

    def test_dos_auditorias_en_el_mismo_proceso_dan_el_mismo_json(self) -> None:
        self.fixture.fuente(ARTICULO_LIMITE, ARTICULO_ESCALA)
        self.fixture.modulo(MODULO_LIMITE)
        self.fixture.modulo(MODULO_ESCALA, "src/lirpf/2026/escala.catala_en.md")
        self.assertEqual(
            json.dumps(self.fixture.auditar(), sort_keys=True),
            json.dumps(self.fixture.auditar(), sort_keys=True),
        )


class TestEvidencia(BaseR2):
    """`ruta:línea: «fragmento»`, con la línea en la que el fragmento está escrito."""

    def test_la_evidencia_de_la_fuente_apunta_a_la_linea_del_importe(self) -> None:
        self.fixture.fuente(ARTICULO_LIMITE)
        self.fixture.modulo(MODULO_LIMITE)
        evento = self.hallazgo(self.fixture.auditar(), "limite_inclusivo_contradicho")
        evidencia = evento["evidence"][0]
        esperada = self.fixture.linea_de(
            f"sources/lirpf_35_2006/2026/{BOE_LIRPF}.md", "8.000 euros"
        )
        self.assertTrue(evidencia.startswith(f"sources/lirpf_35_2006/2026/{BOE_LIRPF}.md:"))
        self.assertEqual(int(evidencia.split(":")[1]), esperada)

    def test_la_evidencia_de_una_fila_de_tabla_apunta_a_su_fila(self) -> None:
        self.fixture.fuente(ARTICULO_ESCALA)
        self.fixture.modulo(MODULO_ESCALA)
        evento = self.hallazgo(self.fixture.auditar(), "escala_divergente")
        evidencia = evento["evidence"][0]
        esperada = self.fixture.linea_de(
            f"sources/lirpf_35_2006/2026/{BOE_LIRPF}.md", "| 20.200,00 |"
        )
        self.assertEqual(int(evidencia.split(":")[1]), esperada)
        self.assertIn("15,00", evidencia)

    def test_la_cita_sin_fuente_cita_la_linea_de_la_cita(self) -> None:
        self.fixture.fuente(ARTICULO_LIMITE)
        self.fixture.modulo(MODULO_CITA_SIN_FUENTE)
        evento = self.hallazgo(self.fixture.auditar(), "cita_sin_fuente")
        self.assertTrue(evento["evidence"])
        esperada = self.fixture.linea_de(RUTA_MODULO, "Ley 1/1999")
        self.assertTrue(
            any(
                evidencia.startswith(f"{RUTA_MODULO}:{esperada}:") for evidencia in evento["evidence"]
            ),
            evento["evidence"],
        )
        self.assertEqual(evento["payload"]["claves_citadas"], ["art-4"])

    def test_el_producto_encadenado_cita_la_linea_del_codigo(self) -> None:
        self.fixture.fuente(ARTICULO_LIMITE)
        self.fixture.modulo(MODULO_REDONDEO)
        evento = self.hallazgo(self.fixture.auditar(), "redondeo_encadenado")
        evidencia = evento["evidence"][0]
        esperada = self.fixture.linea_de(RUTA_MODULO, "cohabitation_share")
        self.assertEqual(int(evidencia.split(":")[1]), esperada)
        self.assertIn("cohabitation_share", evidencia)

    def test_toda_evidencia_lleva_fichero_linea_y_fragmento_escrito(self) -> None:
        self.fixture.fuente(
            ARTICULO_LIMITE, ARTICULO_ESCALA, ARTICULO_PLAZO, ARTICULO_FECHAS, ARTICULO_CINCO
        )
        self.fixture.modulo(MODULO_LIMITE)
        self.fixture.modulo(MODULO_ESCALA, "src/lirpf/2026/escala.catala_en.md")
        self.fixture.modulo(MODULO_PLAZO_TASA, "src/lirpf/2026/plazo.catala_en.md")
        self.fixture.modulo(MODULO_FECHAS, "src/lirpf/2026/fechas.catala_en.md")
        self.fixture.modulo(MODULO_CINCO, "src/lirpf/2026/cinco.catala_en.md")
        self.fixture.modulo(MODULO_REDONDEO, "src/lirpf/2026/redondeo.catala_en.md")
        self.fixture.modulo(MODULO_CITA_SIN_FUENTE, "src/lirpf/2026/otra_ley.catala_en.md")
        revisados = 0
        for evento in self.hallazgos(self.fixture.auditar()):
            self.assertTrue(evento["evidence"], evento["payload"].get("clase"))
            for evidencia in evento["evidence"]:
                encontrado = PATRON_EVIDENCIA.match(evidencia)
                self.assertIsNotNone(
                    encontrado, f"evidencia sin ruta:línea: «fragmento»: {evidencia}"
                )
                ruta = self.fixture.raiz / encontrado.group("ruta")
                self.assertTrue(ruta.is_file(), evidencia)
                lineas = ruta.read_text(encoding="utf-8").splitlines()
                numero = int(encontrado.group("linea"))
                self.assertTrue(1 <= numero <= len(lineas), evidencia)
                self.assertIn(
                    normaliza(encontrado.group("fragmento")),
                    normaliza(lineas[numero - 1]),
                    f"el fragmento no está escrito en la línea citada: {evidencia}",
                )
                revisados += 1
        self.assertGreater(revisados, 10)


class TestFalsosRespaldos(BaseR2):
    """Un respaldo tiene que ser del mismo hecho, no del mismo número."""

    def test_un_porcentaje_no_respalda_un_plazo(self) -> None:
        self.fixture.fuente(ARTICULO_PLAZO)
        self.fixture.modulo(MODULO_PLAZO_TASA)
        evento = self.hallazgo(self.fixture.auditar(), "plazo_no_modelado")
        self.assertEqual(evento["payload"]["severidad"], "indicio")
        self.assertTrue(evento["review_required"])
        self.assertIn("cinco períodos impositivos", evento["evidence"][0])

    def test_un_identificador_con_unidad_si_respalda_el_plazo(self) -> None:
        self.fixture.fuente(ARTICULO_PLAZO)
        self.fixture.modulo(MODULO_PLAZO_IDENTIFICADOR)
        self.assertNotIn("plazo_no_modelado", self.clases(self.fixture.auditar()))

    def test_una_fecha_sin_respaldo_no_se_tapa_con_otra_que_si_lo_esta(self) -> None:
        self.fixture.fuente(ARTICULO_FECHAS)
        self.fixture.modulo(MODULO_FECHAS)
        evento = self.hallazgo(self.fixture.auditar(), "fecha_sin_respaldo")
        self.assertEqual(evento["payload"]["valores"]["catala"], ["20260701"])
        self.assertTrue(
            any("2026-07-01" in evidencia for evidencia in evento["evidence"]),
            evento["evidence"],
        )
        self.assertFalse(
            any("2026-01-01" in evidencia for evidencia in evento["evidence"]),
            evento["evidence"],
        )

    def test_la_cobertura_no_concilia_un_importe_con_un_porcentaje(self) -> None:
        self.fixture.fuente(ARTICULO_CINCO)
        self.fixture.modulo(MODULO_CINCO)
        apartados = self.cobertura(self.fixture.auditar())["payload"]["apartados"]
        self.assertEqual(len(apartados), 1)
        self.assertEqual(apartados[0]["conciliados"], 0)
        self.assertEqual(apartados[0]["estado"], "sin_respaldo")


class TestExcepciones(BaseR2):
    """La excepción modelada se reconoce por su scope, no por su línea."""

    def test_la_excepcion_al_principio_del_scope_cuenta_como_modelada(self) -> None:
        self.fixture.fuente(ARTICULO_SALVO)
        self.fixture.modulo(MODULO_SALVO_PRINCIPIO)
        self.assertNotIn("excepcion_no_modelada", self.clases(self.fixture.auditar()))

    def test_la_excepcion_de_otro_scope_no_cuenta(self) -> None:
        self.fixture.fuente(ARTICULO_SALVO)
        self.fixture.modulo(MODULO_SALVO_OTRO_SCOPE)
        evento = self.hallazgo(self.fixture.auditar(), "excepcion_no_modelada")
        self.assertEqual(evento["payload"]["severidad"], "indicio")
        self.assertTrue(evento["review_required"])
        self.assertIn("salvo", evento["evidence"][0])


class TestCasosInciertos(BaseR2):
    """Lo que sigue siendo una duda se publica como revisión, nunca como error."""

    def test_ningun_caso_nuevo_se_disfraza_de_error(self) -> None:
        self.fixture.fuente(ARTICULO_PLAZO, ARTICULO_FECHAS, ARTICULO_CINCO, ARTICULO_SALVO)
        self.fixture.modulo(MODULO_PLAZO_TASA)
        self.fixture.modulo(MODULO_FECHAS, "src/lirpf/2026/fechas.catala_en.md")
        self.fixture.modulo(MODULO_CINCO, "src/lirpf/2026/cinco.catala_en.md")
        self.fixture.modulo(MODULO_SALVO_OTRO_SCOPE, "src/lirpf/2026/salvo.catala_en.md")
        eventos = self.fixture.auditar()
        esperadas = {"plazo_no_modelado", "fecha_sin_respaldo", "excepcion_no_modelada"}
        vistas = {clase for clase in self.clases(eventos) if clase in esperadas}
        self.assertEqual(vistas, esperadas)
        for evento in self.hallazgos(eventos):
            if evento["payload"].get("clase") not in esperadas:
                continue
            self.assertEqual(evento["payload"]["severidad"], "indicio")
            self.assertTrue(evento["review_required"])


if __name__ == "__main__":
    unittest.main()
