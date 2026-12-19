"""Tests de `scripts/lg_inv_inventario.py` (inventario maestro INV19 3/12).

Se ejecutan sin red, sin Catala y sin tocar `sources/` ni `src/`: el repo de prueba se construye en
un directorio temporal con la forma de los ficheros reales (`MANIFEST`, fuentes de legalize-es con
cabeceras `###### Artículo N.` y módulos con bloques `catala`), y el inventario de LG19 se reutiliza
tal cual sobre ese repo.

Lo que fijan:

1. **Clave por versión y unidad** (`source_id|tax_year|commit|sha256|unidad_id`): distinta por
   apartado, distinta por versión, y con discriminante cuando la versión no trae commit ni huella.
2. **Sin doble conteo**: el contenedor de un precepto no cuenta, solo cuenta una versión por unidad,
   la histórica se conserva sin contar y dos entradas con el mismo `(commit, sha256)` son una.
3. **Sin perder historial**: cada versión vive en su registro, el historial acumula una entrada por
   huella y nada se borra al cambiar de redacción.
4. **Delta incremental e idempotente**: la primera pasada emite todo, reaplicarla no emite nada, un
   cambio de texto o de formalización emite `actualizado` con sus campos, y una entrada retirada del
   manifiesto emite `retirado`.
5. **Ingestión de eventos** de los demás módulos `lg_*` como anotación y evidencia.
6. **Almacén reconstruible** desde el manifiesto y los registros, con huellas deterministas.
7. **Esquema comprobable** (`esquema`, `validar_eventos`) y contrato de la CLI y de la exportación.
"""

from __future__ import annotations

import contextlib
import importlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_backlog  # noqa: E402
import lg_inv_inventario  # noqa: E402

COMMIT_LIRPF = "a" * 40
COMMIT_SNAPSHOT = "b" * 40
COMMIT_HISTORICA = "c" * 40
COMMIT_RIRPF = "d" * 40
COMMIT_CCAA = "e" * 40

SHA_LIRPF = "1" * 64
SHA_SNAPSHOT = "2" * 64
SHA_HISTORICA = "3" * 64
SHA_RIRPF = "4" * 64
SHA_CCAA = "5" * 64

MANIFEST = {
    "source_repo": "https://example.invalid/legalize-es",
    "norms": [
        {
            "id": "LIRPF_35_2006",
            "boe_id": "BOE-A-2006-20764",
            "tax_year": 2026,
            "local_path": "sources/lirpf/2026/BOE-A-2006-20764.md",
            "sha256": SHA_LIRPF,
            "commit": COMMIT_LIRPF,
        },
        {
            # Instantánea de 2026: declara el art. 24 entero y el art. 85.1.
            "id": "LIRPF_35_2006_PRE2027",
            "boe_id": "BOE-A-2006-20764",
            "tax_year": 2026,
            "local_path": "sources/lirpf/2026/pre2027/BOE-A-2006-20764.pre2027.md",
            "sha256": SHA_SNAPSHOT,
            "commit": COMMIT_SNAPSHOT,
            "snapshot_of": "LIRPF_35_2006",
            "use_for": ["LIRPF art. 24", "LIRPF art. 85 (apartado 1)"],
        },
        {
            # Espejo: mismo commit y misma huella que la base, así que es la misma versión.
            "id": "LIRPF_35_2006_ESPEJO",
            "boe_id": "BOE-A-2006-20764",
            "tax_year": 2026,
            "local_path": "sources/lirpf/2026/espejo/BOE-A-2006-20764.espejo.md",
            "sha256": SHA_LIRPF,
            "commit": COMMIT_LIRPF,
            "snapshot_of": "LIRPF_35_2006",
            "use_for": ["LIRPF art. 22"],
        },
        {
            # Histórica: redacción de 2012 que ya no rige y que se conserva sin contar.
            "id": "LIRPF_35_2006_PRE2013",
            "boe_id": "BOE-A-2006-20764",
            "tax_year": 2012,
            "local_path": "sources/lirpf/2012/BOE-A-2006-20764.pre2013.md",
            "sha256": SHA_HISTORICA,
            "commit": COMMIT_HISTORICA,
            "historical_of": "LIRPF_35_2006",
            "use_for": ["LIRPF art. 68.1"],
        },
        {
            "id": "RIRPF_439_2007",
            "boe_id": "BOE-A-2007-6820",
            "local_path": "sources/lirpf/2026/BOE-A-2007-6820.md",
            "sha256": SHA_RIRPF,
            "commit": COMMIT_RIRPF,
        },
        {
            "id": "CCAA_TESTLAND",
            "boe_id": "BOE-A-9999-1",
            "tax_year": 2026,
            "local_path": "sources/ccaa/2026/testland/BOE-A-9999-1.md",
            "sha256": SHA_CCAA,
            "commit": COMMIT_CCAA,
        },
        {
            # Sin `boe_id`, `tax_year`, `commit` ni huella: la clave necesita discriminante.
            "id": "LEY_SIN_HUELLA",
            "local_path": "sources/aux/2026/BOE-A-2020-1.md",
        },
    ],
}

SOURCE_LIRPF = """# Ley 35/2006, de 28 de diciembre, del Impuesto sobre la Renta de las Personas Físicas

##### PREÁMBULO

Texto del preámbulo que no es de ningún precepto.

###### Artículo 22. Rendimientos íntegros del capital inmobiliario.

Tendrán la consideración de rendimientos íntegros los que deriven del arrendamiento.

###### Artículo 24. Rendimiento en caso de parentesco.

1\\. El rendimiento neto no podrá ser inferior al 10 por ciento del valor catastral.

2\\. Se aplicará lo dispuesto en el apartado anterior.

###### Artículo 68. Deducciones.

1\\. Deducción por inversión en vivienda habitual.

2\\. Otra deducción.

###### Artículo 85. Mínimo personal y familiar.

1\\. El mínimo del contribuyente será de 5.550 euros.

2\\. El mínimo por descendientes se elevará en 1.150 euros.

###### Disposición adicional primera. Régimen de prueba.

Texto de la disposición adicional primera.
"""

SOURCE_SNAPSHOT = """# Ley 35/2006, de 28 de diciembre, del Impuesto sobre la Renta de las Personas Físicas

###### Artículo 24. Rendimiento en caso de parentesco.

1\\. Redacción vigente en 2026 del primer apartado.

2\\. Redacción vigente en 2026 del segundo apartado.

###### Artículo 85. Mínimo personal y familiar.

1\\. El mínimo del contribuyente será de 5.550 euros en la redacción de 2026.
"""

SOURCE_ESPEJO = """# Ley 35/2006, de 28 de diciembre, del Impuesto sobre la Renta de las Personas Físicas

###### Artículo 22. Rendimientos íntegros del capital inmobiliario.

Tendrán la consideración de rendimientos íntegros los que deriven del arrendamiento.
"""

SOURCE_HISTORICA = """# Ley 35/2006, de 28 de diciembre, del Impuesto sobre la Renta de las Personas Físicas

###### Artículo 68. Deducciones.

1\\. Deducción por inversión en vivienda habitual, redacción vigente a 31-12-2012.
"""

SOURCE_RIRPF = """# Real Decreto 439/2007, de 30 de marzo, del Reglamento del IRPF

###### Artículo 15. Rentas notoriamente irregulares.

Se entiende por rentas notoriamente irregulares las siguientes.
"""

SOURCE_CCAA = """# Ley 1/2020, de 1 de enero, de la comunidad de prueba

###### Artículo 4. Escala autonómica.

1\\. La escala será la siguiente.

2\\. Se aplicará un tipo del 10 por ciento.
"""

SOURCE_AUX = """# Ley 7/2020, de 1 de enero, de prueba

###### Artículo 3. Regla de prueba.

Se aplicará un tipo del 5 por ciento.
"""

MODULE_DEMO = """> Module Demo

# Módulo de prueba del inventario maestro

```catala
scope DemoScope:
  # Art. 22 LIRPF: rendimientos íntegros del capital inmobiliario.
  definition gross equals net

  # Art. 24.1 LIRPF: el rendimiento neto no puede ser inferior al 10 por ciento.
  definition floor equals cap

  # Art. 85.1 LIRPF: mínimo del contribuyente.
  definition minimum equals base
```
"""

COVERAGE = """# Cobertura

| Norma | Artículo | Descripción | Módulo Catala | Estado | Golden AEAT | Notas |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| LIRPF | Art. 24.1 | Parentesco | `src/lirpf/2026/demo.catala_en.md` | `pendiente` | 0 | — |
"""


def build_repo(base: Path) -> Path:
    """Escribe el repo mínimo de prueba y devuelve su raíz."""

    files = {
        "sources/MANIFEST.json": json.dumps(MANIFEST, ensure_ascii=False, indent=2),
        "sources/lirpf/2026/BOE-A-2006-20764.md": SOURCE_LIRPF,
        "sources/lirpf/2026/pre2027/BOE-A-2006-20764.pre2027.md": SOURCE_SNAPSHOT,
        "sources/lirpf/2026/espejo/BOE-A-2006-20764.espejo.md": SOURCE_ESPEJO,
        "sources/lirpf/2012/BOE-A-2006-20764.pre2013.md": SOURCE_HISTORICA,
        "sources/lirpf/2026/BOE-A-2007-6820.md": SOURCE_RIRPF,
        "sources/ccaa/2026/testland/BOE-A-9999-1.md": SOURCE_CCAA,
        "sources/aux/2026/BOE-A-2020-1.md": SOURCE_AUX,
        "src/lirpf/2026/demo.catala_en.md": MODULE_DEMO,
        "docs/COVERAGE.md": COVERAGE,
    }
    for relative, content in files.items():
        path = base / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return base


def _evento(kind: str, article: str | None, boe_id: str | None = None, **extra: object) -> dict:
    """Evento de otro módulo de la línea, con el contrato común relleno."""

    event = {
        "kind": kind,
        "boe_id": boe_id or "BOE-A-2006-20764",
        "article": article,
        "tax_year": 2026,
        "source_commit": "f" * 40,
        "evidence": [f"sources/lirpf/2026/BOE-A-2006-20764.md#{article or 'fichero'}"],
        "review_required": True,
        "payload": {},
    }
    event.update(extra)
    return event


class BaseInventario(unittest.TestCase):
    """Repo temporal nuevo por test y accesos cortos al almacén."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = build_repo(Path(self._tmp.name))
        self.almacen = lg_inv_inventario.almacen(self.root, [])
        self.unidades = {unidad["clave"]: unidad for unidad in self.almacen["unidades"]}

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def unidades_de(self, unidad_id: str) -> list[dict]:
        return [unidad for unidad in self.almacen["unidades"] if unidad["unidad_id"] == unidad_id]

    def unidad(self, unidad_id: str, entrada: str | None = None) -> dict:
        candidatas = self.unidades_de(unidad_id)
        if entrada is not None:
            candidatas = [
                unidad
                for unidad in candidatas
                if entrada in unidad["version"]["entradas"]
            ]
        self.assertEqual(len(candidatas), 1, f"unidades de {unidad_id}: {len(candidatas)}")
        return candidatas[0]

    def escribir(self, relativa: str, contenido: str) -> None:
        (self.root / relativa).write_text(contenido, encoding="utf-8")

    def manifest(self) -> dict:
        return json.loads((self.root / "sources/MANIFEST.json").read_text(encoding="utf-8"))

    def guardar_manifest(self, datos: dict) -> None:
        self.escribir("sources/MANIFEST.json", json.dumps(datos, ensure_ascii=False, indent=2))

    def arbol(self) -> list[str]:
        return sorted(
            f"{ruta.relative_to(self.root).as_posix()}"
            for ruta in self.root.rglob("*")
            if ruta.is_file()
        )


class ContratoTests(BaseInventario):
    def test_evento_cumple_el_contrato_comun(self) -> None:
        eventos = lg_inv_inventario.run(self.root, [])
        self.assertTrue(eventos)
        esperado = {
            "kind",
            "boe_id",
            "article",
            "tax_year",
            "source_commit",
            "evidence",
            "review_required",
            "payload",
        }
        for evento in eventos:
            self.assertEqual(set(evento), esperado)
            self.assertEqual(evento["kind"], "inv_inventario")
            self.assertIsInstance(evento["review_required"], bool)
            self.assertIsInstance(evento["evidence"], list)
            self.assertTrue(all(isinstance(item, str) for item in evento["evidence"]))
            self.assertEqual(evento["payload"]["schema"], "quod.lg.inv.unidad/1")
        self.assertEqual(lg_inv_inventario.validar_eventos(eventos), [])

    def test_payload_lleva_source_id_unit_path_y_datos_del_contrato(self) -> None:
        eventos = lg_inv_inventario.run(self.root, [])
        apartado = [
            e
            for e in eventos
            if e["payload"]["unidad_id"] == "art-24.1"
            and e["payload"]["version"]["entradas"] == ["LIRPF_35_2006_PRE2027"]
        ][0]
        payload = apartado["payload"]
        self.assertEqual(payload["source_id"], "LIRPF_35_2006")
        self.assertEqual(payload["unit_path"], ["1"])
        self.assertEqual(payload["nivel"], "apartado")
        self.assertEqual(apartado["article"], "art-24")
        self.assertEqual(payload["version"]["entradas"], ["LIRPF_35_2006_PRE2027"])
        self.assertEqual(payload["version"]["rol"], "instantanea")
        self.assertEqual(payload["estado"], "nuevo")
        self.assertEqual(payload["datos"]["estado_inventario"], "formalizado")
        self.assertTrue(payload["historial"])
        self.assertEqual(payload["historial"][-1]["huella"], payload["huella"])

    def test_el_articulo_lleva_unit_path_vacio(self) -> None:
        eventos = lg_inv_inventario.run(self.root, [])
        contenedor = [
            e
            for e in eventos
            if e["payload"]["unidad_id"] == "art-24"
            and e["payload"]["nivel"] == "articulo"
            and e["payload"]["version"]["entradas"] == ["LIRPF_35_2006_PRE2027"]
        ][0]
        self.assertEqual(contenedor["payload"]["unit_path"], [])
        self.assertEqual(contenedor["payload"]["unidad_id"], "art-24")

    def test_run_no_escribe_ni_muta_la_entrada(self) -> None:
        antes = self.arbol()
        eventos = [_evento("monitor", "art-24")]
        copia = json.loads(json.dumps(eventos))
        lg_inv_inventario.run(self.root, eventos)
        self.assertEqual(antes, self.arbol())
        self.assertEqual(eventos, copia)

    def test_determinista(self) -> None:
        primera = lg_inv_inventario.run(self.root, [])
        segunda = lg_inv_inventario.run(self.root, [])
        self.assertEqual(
            json.dumps(primera, ensure_ascii=False, sort_keys=True),
            json.dumps(segunda, ensure_ascii=False, sort_keys=True),
        )
        self.assertEqual(
            lg_inv_inventario.almacen(self.root, [])["huella"],
            lg_inv_inventario.almacen(self.root, [])["huella"],
        )

    def test_repo_sin_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as vacio:
            self.assertEqual(lg_inv_inventario.run(Path(vacio), []), [])
            almacen = lg_inv_inventario.almacen(Path(vacio), [])
            self.assertEqual(almacen["unidades"], [])
            self.assertTrue(almacen["limites"])

    def test_tax_year_y_commit_null_cuando_falta_el_dato(self) -> None:
        eventos = {
            e["payload"]["clave"]: e for e in lg_inv_inventario.run(self.root, [])
        }
        sin_datos = [
            e
            for e in eventos.values()
            if e["payload"]["source_id"] == "RIRPF_439_2007"
        ][0]
        self.assertIsNone(sin_datos["tax_year"])
        self.assertIsNotNone(sin_datos["source_commit"])
        self.assertEqual(sin_datos["boe_id"], "BOE-A-2007-6820")


class ClaveTests(BaseInventario):
    def test_clave_por_version_y_unidad(self) -> None:
        unidad = self.unidad("art-24.1", "LIRPF_35_2006_PRE2027")
        self.assertEqual(
            unidad["clave"],
            "|".join(
                [
                    "LIRPF_35_2006",
                    "2026",
                    COMMIT_SNAPSHOT,
                    SHA_SNAPSHOT,
                    "art-24.1",
                ]
            ),
        )

    def test_la_clave_cambia_con_el_apartado_y_con_la_version(self) -> None:
        base = self.unidad("art-24.1", "LIRPF_35_2006")["clave"]
        hermano = self.unidad("art-24.2", "LIRPF_35_2006")["clave"]
        instantanea = self.unidad("art-24.1", "LIRPF_35_2006_PRE2027")["clave"]
        self.assertNotEqual(base, hermano)
        self.assertNotEqual(base, instantanea)
        self.assertTrue(base.endswith("|art-24.1"))
        self.assertTrue(hermano.endswith("|art-24.2"))

    def test_clave_lleva_discriminante_si_no_hay_commit_ni_huella(self) -> None:
        unidad = self.unidad("art-3")
        self.assertIn("|entrada:LEY_SIN_HUELLA|art-3", unidad["clave"])
        self.assertIsNone(unidad["version"]["commit"])
        self.assertIsNone(unidad["version"]["sha256"])
        evento = [
            e
            for e in lg_inv_inventario.run(self.root, [])
            if e["payload"]["unidad_id"] == "art-3"
        ][0]
        self.assertIsNone(evento["boe_id"])
        self.assertIsNone(evento["tax_year"])
        self.assertIsNone(evento["source_commit"])

    def test_unidad_id_compone_articulo_y_apartado(self) -> None:
        self.assertEqual(lg_inv_inventario.unidad_id_de("art-24", []), "art-24")
        self.assertEqual(lg_inv_inventario.unidad_id_de("art-24", ["1"]), "art-24.1")
        self.assertEqual(lg_inv_inventario.unidad_id_de("da-1", []), "da-1")


class SinDobleConteoTests(BaseInventario):
    def test_el_contenedor_no_cuenta_y_sus_hojas_si(self) -> None:
        contenedor = self.unidad("art-24", "LIRPF_35_2006_PRE2027")
        self.assertEqual(contenedor["nivel"], "articulo")
        self.assertFalse(contenedor["cuenta"])
        self.assertEqual(contenedor["motivo_no_cuenta"], "contenedor_de_apartados:2")
        hoja = self.unidad("art-24.1", "LIRPF_35_2006_PRE2027")
        self.assertTrue(hoja["cuenta"])
        self.assertIsNone(hoja["motivo_no_cuenta"])

    def test_una_sola_version_contable_por_unidad(self) -> None:
        base = self.unidad("art-24.1", "LIRPF_35_2006")
        instantanea = self.unidad("art-24.1", "LIRPF_35_2006_PRE2027")
        self.assertFalse(base["cuenta"])
        self.assertEqual(
            base["motivo_no_cuenta"], "redaccion_sustituida_por:LIRPF_35_2006_PRE2027"
        )
        self.assertTrue(instantanea["cuenta"])
        contables = [
            unidad
            for unidad in self.unidades_de("art-24.1")
            if unidad["cuenta"]
        ]
        self.assertEqual(len(contables), 1)

    def test_la_redaccion_historica_se_conserva_y_no_cuenta(self) -> None:
        historica = self.unidad("art-68.1", "LIRPF_35_2006_PRE2013")
        self.assertEqual(historica["version"]["rol"], "historica")
        self.assertFalse(historica["cuenta"])
        self.assertEqual(historica["motivo_no_cuenta"], "redaccion_historica:2012")
        self.assertEqual(historica["version"]["tax_year"], 2012)
        # La base del art. 68.1 sigue contando: la histórica no le roba el sitio.
        base = self.unidad("art-68.1", "LIRPF_35_2006")
        self.assertTrue(base["cuenta"])

    def test_el_precepto_sin_apartados_numerados_cuenta_como_articulo(self) -> None:
        articulo = self.unidad("art-22")
        self.assertEqual(articulo["nivel"], "articulo")
        self.assertEqual(articulo["unit_path"], [])
        self.assertTrue(articulo["cuenta"])
        adicional = self.unidad("da-1")
        self.assertTrue(adicional["cuenta"])

    def test_entradas_con_la_misma_huella_son_una_sola_version(self) -> None:
        articulo = self.unidad("art-22")
        self.assertEqual(
            sorted(articulo["version"]["entradas"]),
            ["LIRPF_35_2006", "LIRPF_35_2006_ESPEJO"],
        )
        self.assertEqual(self.almacen["no_doble_conteo"]["versiones_fundidas"], 1)
        self.assertEqual(self.almacen["no_doble_conteo"]["entradas_fundidas"], 2)
        self.assertEqual(len(self.unidades_de("art-22")), 1)

    def test_las_dos_versiones_del_articulo_24_estan_en_el_almacen(self) -> None:
        entradas = {
            tuple(unidad["version"]["entradas"]) for unidad in self.unidades_de("art-24.1")
        }
        self.assertEqual(
            entradas,
            {("LIRPF_35_2006",), ("LIRPF_35_2006_PRE2027",)},
        )

    def test_contables_coinciden_con_el_denominador_de_la_cobertura(self) -> None:
        medido = lg_backlog.build_cobertura(self.root, [], nivel="norma")
        contables = [unidad for unidad in self.almacen["unidades"] if unidad["cuenta"]]
        self.assertEqual(len(contables), medido["denominadores"]["apartados"])
        self.assertEqual(
            len({(unidad["source_id"], unidad["article"]) for unidad in contables}),
            medido["denominadores"]["preceptos"],
        )
        informe = lg_inv_inventario.verificar(self.root, [], cobertura=True)
        denominador = [
            comprobacion
            for comprobacion in informe["comprobaciones"]
            if comprobacion["id"] == "denominador_coincide_con_lg_backlog"
        ][0]
        self.assertTrue(denominador["ok"], denominador["detalle"])

    def test_todas_las_fuentes_tienen_su_rol(self) -> None:
        roles = {fuente["id"]: fuente["rol"] for fuente in self.almacen["fuentes"]}
        self.assertEqual(roles["LIRPF_35_2006"], "base")
        self.assertEqual(roles["LIRPF_35_2006_PRE2027"], "instantanea")
        self.assertEqual(roles["LIRPF_35_2006_PRE2013"], "historica")
        suma = [
            fuente["id"]
            for fuente in self.almacen["fuentes"]
            if fuente["suma_al_denominador"]
        ]
        self.assertNotIn("LIRPF_35_2006_PRE2027", suma)


class DeltaTests(BaseInventario):
    def test_primera_pasada_emite_todo_y_reaplicar_no_emite_nada(self) -> None:
        eventos = lg_inv_inventario.run(self.root, [])
        self.assertEqual(len(eventos), len(self.almacen["unidades"]))
        self.assertTrue(all(e["payload"]["estado"] == "nuevo" for e in eventos))
        self.assertEqual(lg_inv_inventario.run(self.root, eventos), [])

    def test_un_cambio_de_texto_emite_actualizado_con_su_campo(self) -> None:
        eventos = lg_inv_inventario.run(self.root, [])
        self.escribir(
            "sources/lirpf/2026/pre2027/BOE-A-2006-20764.pre2027.md",
            SOURCE_SNAPSHOT.replace(
                "Redacción vigente en 2026 del primer apartado.",
                "Redacción corregida del primer apartado.",
            ),
        )
        delta = lg_inv_inventario.run(self.root, eventos)
        claves = {evento["payload"]["unidad_id"] for evento in delta}
        self.assertIn("art-24.1", claves)
        self.assertNotIn("art-85.1", claves)
        hoja = [e for e in delta if e["payload"]["unidad_id"] == "art-24.1"][0]
        self.assertEqual(hoja["payload"]["estado"], "actualizado")
        self.assertIn("texto", hoja["payload"]["cambios"])
        self.assertEqual(len(hoja["payload"]["historial"]), 2)

    def test_un_cambio_de_formalizacion_emite_actualizado(self) -> None:
        eventos = lg_inv_inventario.run(self.root, [])
        self.escribir(
            "src/lirpf/2026/demo.catala_en.md",
            MODULE_DEMO.replace(
                "  # Art. 85.1 LIRPF: mínimo del contribuyente.\n  definition minimum equals base\n",
                "  # Art. 85.1 LIRPF: mínimo del contribuyente.\n  definition minimum equals base\n\n"
                "  # Art. 85.2 LIRPF: mínimo por descendientes.\n  definition children equals base\n",
            ),
        )
        delta = lg_inv_inventario.run(self.root, eventos)
        hoja = [e for e in delta if e["payload"]["unidad_id"] == "art-85.2"][0]
        self.assertEqual(hoja["payload"]["estado"], "actualizado")
        self.assertIn("estado_inventario", hoja["payload"]["cambios"])
        self.assertIn("evidencia_de_formalizacion", hoja["payload"]["cambios"])
        self.assertEqual(hoja["payload"]["datos"]["estado_inventario"], "formalizado")

    def test_el_historial_no_pierde_la_huella_anterior(self) -> None:
        primera = lg_inv_inventario.run(self.root, [])
        inicial = [
            e
            for e in primera
            if e["payload"]["unidad_id"] == "art-24.2"
            and e["payload"]["version"]["entradas"] == ["LIRPF_35_2006_PRE2027"]
        ][0]
        huella_inicial = inicial["payload"]["huella"]
        self.escribir(
            "sources/lirpf/2026/pre2027/BOE-A-2006-20764.pre2027.md",
            SOURCE_SNAPSHOT.replace(
                "Redacción vigente en 2026 del segundo apartado.",
                "Redacción corregida del segundo apartado.",
            ),
        )
        segunda = lg_inv_inventario.run(self.root, primera)
        actualizada = [
            e
            for e in segunda
            if e["payload"]["unidad_id"] == "art-24.2"
            and e["payload"]["version"]["entradas"] == ["LIRPF_35_2006_PRE2027"]
        ][0]
        huellas = [entrada["huella"] for entrada in actualizada["payload"]["historial"]]
        self.assertEqual(huellas[0], huella_inicial)
        self.assertEqual(huellas[-1], actualizada["payload"]["huella"])
        self.assertNotEqual(huellas[0], huellas[-1])
        self.assertEqual([entrada["estado"] for entrada in actualizada["payload"]["historial"]],
                         ["nuevo", "actualizado"])

    def test_una_entrada_retirada_del_manifiesto_emite_retirado(self) -> None:
        eventos = lg_inv_inventario.run(self.root, [])
        manifest = self.manifest()
        manifest["norms"] = [
            norm for norm in manifest["norms"] if norm["id"] != "LIRPF_35_2006_PRE2013"
        ]
        self.guardar_manifest(manifest)
        delta = lg_inv_inventario.run(self.root, eventos)
        retirados = [e for e in delta if e["payload"]["estado"] == "retirado"]
        self.assertEqual(len(retirados), 1)
        retirado = retirados[0]
        self.assertEqual(retirado["payload"]["unidad_id"], "art-68.1")
        self.assertEqual(retirado["payload"]["version"]["rol"], "historica")
        self.assertIsNone(retirado["payload"]["datos"])
        self.assertEqual(retirado["payload"]["motivo_no_cuenta"], "retirada_del_manifiesto")
        self.assertTrue(retirado["payload"]["historial"])
        almacen = lg_inv_inventario.almacen(self.root, eventos)
        self.assertEqual(almacen["delta"]["por_estado"]["retirado"], 1)
        self.assertEqual(almacen["indice"]["retiradas"], 1)

    def test_ingiere_la_historia_de_eventos_parciales(self) -> None:
        eventos = lg_inv_inventario.run(self.root, [])
        original = [
            e
            for e in eventos
            if e["payload"]["unidad_id"] == "art-24.2"
            and e["payload"]["version"]["entradas"] == ["LIRPF_35_2006_PRE2027"]
        ][0]
        # Un evento sin `payload.historial`: se recompone con `huella` y `version`.
        parcial = {
            "kind": "inv_inventario",
            "boe_id": original["boe_id"],
            "article": original["article"],
            "tax_year": original["tax_year"],
            "source_commit": original["source_commit"],
            "evidence": original["evidence"],
            "review_required": original["review_required"],
            "payload": {
                key: valor
                for key, valor in original["payload"].items()
                if key != "historial"
            },
        }
        self.escribir(
            "sources/lirpf/2026/pre2027/BOE-A-2006-20764.pre2027.md",
            SOURCE_SNAPSHOT.replace(
                "Redacción vigente en 2026 del segundo apartado.",
                "Otra redacción del segundo apartado.",
            ),
        )
        delta = lg_inv_inventario.run(self.root, [parcial])
        actualizada = [
            e
            for e in delta
            if e["payload"]["unidad_id"] == "art-24.2"
            and e["payload"]["version"]["entradas"] == ["LIRPF_35_2006_PRE2027"]
        ][0]
        self.assertEqual(actualizada["payload"]["estado"], "actualizado")
        self.assertEqual(len(actualizada["payload"]["historial"]), 2)

    def test_reaplicar_un_delta_parcial_no_duplica_historial(self) -> None:
        eventos = lg_inv_inventario.run(self.root, [])
        otra_vez = lg_inv_inventario.almacen(self.root, eventos + eventos)
        self.assertEqual(otra_vez["delta"]["por_estado"]["sin_cambio"], len(eventos))
        for unidad in otra_vez["unidades"]:
            huellas = [entrada["huella"] for entrada in unidad["historial"]]
            self.assertEqual(len(huellas), len(set(huellas)))


class IngestaTests(BaseInventario):
    def test_anota_los_eventos_de_otros_modulos(self) -> None:
        eventos = [
            _evento("monitor", "art-24"),
            _evento("grafo", "art-24"),
            _evento("cola", "art-68"),
        ]
        almacen = lg_inv_inventario.almacen(self.root, eventos)
        anotada = [
            unidad for unidad in almacen["unidades"] if unidad["unidad_id"] == "art-24.1"
        ][0]
        self.assertEqual(anotada["ingesta"]["total"], 2)
        self.assertEqual(anotada["ingesta"]["por_kind"], {"grafo": 1, "monitor": 1})
        self.assertTrue(anotada["review_required"])
        self.assertEqual(almacen["ingesta"]["ajenos"], 3)
        self.assertEqual(almacen["ingesta"]["por_kind"], {"cola": 1, "grafo": 1, "monitor": 1})
        self.assertEqual(almacen["ingesta"]["unidades_anotadas"], 2)

    def test_los_eventos_propios_no_se_anotan_como_ajenos(self) -> None:
        eventos = lg_inv_inventario.run(self.root, [])
        almacen = lg_inv_inventario.almacen(self.root, eventos)
        self.assertEqual(almacen["ingesta"]["ajenos"], 0)
        self.assertEqual(almacen["ingesta"]["propios"], len(eventos))
        self.assertEqual(almacen["ingesta"]["descartados"], 0)

    def test_ignora_eventos_propios_sin_clave(self) -> None:
        roto = {
            "kind": "inv_inventario",
            "boe_id": None,
            "article": None,
            "tax_year": None,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {},
        }
        almacen = lg_inv_inventario.almacen(self.root, [roto])
        self.assertEqual(almacen["ingesta"]["descartados"], 1)
        self.assertEqual(almacen["delta"]["por_estado"]["nuevo"], len(almacen["unidades"]))

    def test_un_evento_de_otro_modulo_no_crea_unidades(self) -> None:
        eventos = [_evento("monitor", "art-999", boe_id="BOE-A-0000")]
        almacen = lg_inv_inventario.almacen(self.root, eventos)
        self.assertEqual(
            len(almacen["unidades"]), len(lg_inv_inventario.almacen(self.root, [])["unidades"])
        )
        self.assertEqual(almacen["ingesta"]["unidades_anotadas"], 0)


class AlmacenTests(BaseInventario):
    def test_invariantes_en_verde(self) -> None:
        self.assertEqual([i["id"] for i in self.almacen["invariantes"]][:8], [
            "claves_unicas",
            "suma_del_delta",
            "historial_coherente",
            "una_version_contable_por_unidad",
            "contenedor_no_cuenta",
            "cita_no_formaliza",
            "evidencia_obligatoria",
            "reconstruible_desde_registros",
        ])
        self.assertEqual(
            [i for i in self.almacen["invariantes"] if not i["ok"]], []
        )

    def test_huella_del_manifiesto_y_del_almacen(self) -> None:
        huella = self.almacen["huella"]
        self.assertEqual(set(huella), {"manifiesto", "unidades", "almacen"})
        self.assertRegex(huella["almacen"], r"^[0-9a-f]{64}$")
        manifest = self.manifest()
        manifest["norms"][0]["sha256"] = "0" * 64
        self.guardar_manifest(manifest)
        otra = lg_inv_inventario.almacen(self.root, [])
        self.assertNotEqual(huella["manifiesto"], otra["huella"]["manifiesto"])
        self.assertNotEqual(huella["almacen"], otra["huella"]["almacen"])

    def test_los_registros_reproducen_las_huellas_del_almacen(self) -> None:
        registros = {
            registro["payload"]["clave"]: registro["payload"]["huella"]
            for registro in self.almacen["registros"]
        }
        for unidad in self.almacen["unidades"]:
            self.assertIn(unidad["clave"], registros)
            self.assertEqual(registros[unidad["clave"]], unidad["huella"])
        self.assertEqual(len(registros), len(self.almacen["unidades"]))

    def test_reconstruir_desde_los_registros_no_emite_delta(self) -> None:
        registros = self.almacen["registros"]
        self.assertEqual(lg_inv_inventario.validar_eventos(registros), [])
        self.assertEqual(lg_inv_inventario.run(self.root, registros), [])
        reconstruido = lg_inv_inventario.almacen(self.root, registros)
        self.assertEqual(
            reconstruido["huella"]["unidades"], self.almacen["huella"]["unidades"]
        )

    def test_verificar_en_verde_incluye_la_cobertura(self) -> None:
        informe = lg_inv_inventario.verificar(self.root, [], cobertura=True)
        self.assertTrue(informe["ok"], informe["fallos"])
        identificadores = [c["id"] for c in informe["comprobaciones"]]
        self.assertIn("denominador_coincide_con_lg_backlog", identificadores)
        self.assertIn("delta_es_idempotente", identificadores)

    def test_verificar_detecta_un_almacen_manipulado(self) -> None:
        manipulado = json.loads(json.dumps(self.almacen))
        manipulado["unidades"][0]["huella"] = "0" * 64
        informe = lg_inv_inventario.verificar(
            self.root, [], almacen_dato=manipulado, cobertura=False
        )
        self.assertFalse(informe["ok"])
        fallos = {fallo["id"] for fallo in informe["fallos"]}
        self.assertIn("almacen_guardado_integro", fallos)

    def test_indice_del_almacen(self) -> None:
        indice = self.almacen["indice"]
        self.assertEqual(indice["por_nivel"], {"apartado": 13, "articulo": 10})
        self.assertEqual(indice["unidades"], 23)
        self.assertEqual(indice["contables"], 12)
        self.assertEqual(indice["por_source_id"]["LIRPF_35_2006"]["contables"], 8)
        self.assertEqual(indice["por_source_id"]["LIRPF_35_2006"]["unidades"], 18)
        self.assertEqual(self.almacen["schema"], "quod.lg.inv.almacen/1")
        self.assertTrue(self.almacen["limites"])


class ExportacionTests(BaseInventario):
    def test_exportar_por_nivel_y_norma(self) -> None:
        apartados = lg_inv_inventario.exportar(self.root, [], nivel="apartado")
        articulos = lg_inv_inventario.exportar(self.root, [], nivel="articulo")
        todo = lg_inv_inventario.exportar(self.root, [], nivel="todo")
        self.assertEqual(todo["schema"], "quod.lg.inv.export/1")
        self.assertEqual(
            apartados["resumen"]["por_nivel"],
            {"apartado": len(apartados["unidades"]), "articulo": 0},
        )
        self.assertEqual(
            articulos["resumen"]["por_nivel"],
            {"apartado": 0, "articulo": len(articulos["unidades"])},
        )
        self.assertEqual(
            len(todo["unidades"]), len(apartados["unidades"]) + len(articulos["unidades"])
        )
        filtrado = lg_inv_inventario.exportar(self.root, [], nivel="todo", norma="RIRPF_439_2007")
        self.assertEqual(
            {unidad["source_id"] for unidad in filtrado["unidades"]}, {"RIRPF_439_2007"}
        )

    def test_exportar_lleva_clave_huella_y_evidencia(self) -> None:
        exportacion = lg_inv_inventario.exportar(self.root, [], nivel="apartado")
        unidad = [
            fila
            for fila in exportacion["unidades"]
            if fila["unidad_id"] == "art-24.1" and fila["cuenta"]
        ][0]
        self.assertEqual(unidad["clave"].split("|")[-1], "art-24.1")
        self.assertRegex(unidad["huella"], r"^[0-9a-f]{64}$")
        self.assertTrue(unidad["evidence"])
        self.assertEqual(unidad["estado_inventario"], "formalizado")
        self.assertEqual(unidad["eje"], "completa")
        self.assertTrue(unidad["cuenta"])
        self.assertIn("payload", exportacion["contrato"])
        self.assertRegex(exportacion["huella"]["export"], r"^[0-9a-f]{64}$")

    def test_exportar_limite_y_historial(self) -> None:
        recortado = lg_inv_inventario.exportar(self.root, [], nivel="todo", limite=3)
        self.assertEqual(len(recortado["unidades"]), 3)
        self.assertTrue(recortado["detalle"]["truncado"])
        con_historial = lg_inv_inventario.exportar(
            self.root, [], nivel="apartado", incluir_historial=True
        )
        con_datos = [fila for fila in con_historial["unidades"] if fila["unit_path"] == ["1"]][0]
        self.assertIn("historial", con_datos)
        self.assertIn("datos", con_datos)

    def test_exportar_rechaza_un_nivel_desconocido(self) -> None:
        with self.assertRaises(ValueError):
            lg_inv_inventario.exportar(self.root, [], nivel="provincia")


class EsquemaTests(BaseInventario):
    def test_esquema_documenta_el_evento_y_el_almacen(self) -> None:
        descripcion = lg_inv_inventario.esquema()
        self.assertEqual(descripcion["schema"], "quod.lg.inv.esquema/1")
        self.assertEqual(
            set(descripcion["evento"]["campos"]),
            {
                "kind",
                "boe_id",
                "article",
                "tax_year",
                "source_commit",
                "evidence",
                "review_required",
                "payload",
            },
        )
        self.assertIn("clave", descripcion["evento"])
        self.assertIn("huella", descripcion["evento"])
        self.assertIn("invariantes", descripcion["almacen"])
        self.assertIn("unidades", descripcion["almacen"]["claves"])

    def test_validar_eventos_detecta_los_rotos(self) -> None:
        eventos = lg_inv_inventario.run(self.root, [])
        roto = json.loads(json.dumps(eventos[0]))
        roto["payload"]["estado"] = "sin_cambio"
        roto["payload"]["huella"] = "no-es-una-huella"
        roto["payload"]["unit_path"] = "1"
        roto["article"] = "24"
        roto["review_required"] = "si"
        problemas = lg_inv_inventario.validar_eventos([roto])
        campos = {problema["campo"] for problema in problemas}
        self.assertIn("payload.estado", campos)
        self.assertIn("payload.huella", campos)
        self.assertIn("payload.unit_path", campos)
        self.assertIn("article", campos)
        self.assertIn("review_required", campos)

    def test_validar_eventos_detecta_campos_de_mas_y_de_menos(self) -> None:
        eventos = lg_inv_inventario.run(self.root, [])
        con_extra = json.loads(json.dumps(eventos[0]))
        con_extra["campo_propio"] = 1
        sin_payload = {key: valor for key, valor in eventos[0].items() if key != "payload"}
        problemas = lg_inv_inventario.validar_eventos([con_extra, sin_payload])
        campos = {problema["campo"] for problema in problemas}
        self.assertIn("campos", campos)
        self.assertIn("payload", campos)


class CliTests(BaseInventario):
    def ejecutar(self, *argv: str) -> tuple[int, str, str]:
        salida = io.StringIO()
        errores = io.StringIO()
        with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(errores):
            try:
                codigo = lg_inv_inventario.main(list(argv))
            except SystemExit as salida_sistema:  # pragma: no cover - errores de argparse
                codigo = int(salida_sistema.code or 0)
        return codigo, salida.getvalue(), errores.getvalue()

    def test_run_imprime_el_delta(self) -> None:
        codigo, salida, _ = self.ejecutar("run", "--root", str(self.root))
        self.assertEqual(codigo, 0)
        eventos = json.loads(salida)
        self.assertTrue(eventos)
        self.assertTrue(all(evento["kind"] == "inv_inventario" for evento in eventos))

    def test_run_fail_on_review(self) -> None:
        codigo, salida, _ = self.ejecutar("run", "--root", str(self.root))
        self.assertEqual(codigo, 0)
        eventos = [
            evento
            for evento in json.loads(salida)
            if evento["payload"]["unidad_id"] == "art-24.1"
        ]
        self.assertTrue(eventos)
        eventos[0]["review_required"] = True
        fichero = Path(self._tmp.name) / "eventos.json"
        fichero.write_text(json.dumps(eventos), encoding="utf-8")
        codigo, _, _ = self.ejecutar(
            "run", "--root", str(self.root), "--events", str(fichero), "--fail-on-review"
        )
        self.assertEqual(codigo, 1)

    def test_almacen_y_verificar_por_fichero(self) -> None:
        destino = Path(self._tmp.name) / "almacen.json"
        codigo, _, _ = self.ejecutar(
            "almacen", "--root", str(self.root), "--out", str(destino)
        )
        self.assertEqual(codigo, 0)
        datos = json.loads(destino.read_text(encoding="utf-8"))
        self.assertEqual(datos["schema"], "quod.lg.inv.almacen/1")
        codigo, salida, _ = self.ejecutar(
            "verificar", "--root", str(self.root), "--almacen", str(destino), "--no-cobertura"
        )
        self.assertEqual(codigo, 0)
        self.assertTrue(json.loads(salida)["ok"])

    def test_verificar_sale_con_1_si_falla(self) -> None:
        destino = Path(self._tmp.name) / "almacen.json"
        self.ejecutar("almacen", "--root", str(self.root), "--out", str(destino))
        datos = json.loads(destino.read_text(encoding="utf-8"))
        datos["unidades"][0]["huella"] = "0" * 64
        destino.write_text(json.dumps(datos), encoding="utf-8")
        codigo, salida, _ = self.ejecutar(
            "verificar", "--root", str(self.root), "--almacen", str(destino), "--no-cobertura"
        )
        self.assertEqual(codigo, 1)
        self.assertFalse(json.loads(salida)["ok"])

    def test_exportar_y_esquema(self) -> None:
        codigo, salida, _ = self.ejecutar(
            "exportar", "--root", str(self.root), "--nivel", "articulo"
        )
        self.assertEqual(codigo, 0)
        self.assertEqual(json.loads(salida)["schema"], "quod.lg.inv.export/1")
        codigo, salida, _ = self.ejecutar("esquema", "--pretty")
        self.assertEqual(codigo, 0)
        self.assertIn("payload", json.loads(salida)["evento"])

    def test_eventos_ilegibles_salen_con_2(self) -> None:
        fichero = Path(self._tmp.name) / "roto.json"
        fichero.write_text("{ no es json", encoding="utf-8")
        codigo, _, errores = self.ejecutar(
            "run", "--root", str(self.root), "--events", str(fichero)
        )
        self.assertEqual(codigo, 2)
        self.assertIn("eventos ilegibles", errores)

    def test_el_modulo_se_puede_reimportar(self) -> None:
        modulo = importlib.reload(lg_inv_inventario)
        self.assertEqual(modulo.EVENT_KIND, "inv_inventario")


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
