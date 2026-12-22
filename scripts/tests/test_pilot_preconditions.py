"""Comprueba los rechazos del piloto fuera de la batería de entradas válidas."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


@unittest.skipUnless(shutil.which("catala"), "Requiere el devShell de Quod")
class PilotPreconditionsTest(unittest.TestCase):
    def reject(self, module, scope, fields, assertion):
        path = Path(__file__).resolve().parents[2] / "src/pilot/2026" / (module.lower() + ".catala_en.md")
        # Interpretar el cuerpo original en un fichero efímero, sin crear módulos en src.
        source = path.read_text(encoding="utf-8").removeprefix("> Module " + module + "\n")
        source += f"""
```catala
declaration scope Probe:
  output result scope {scope}

scope Probe:
"""
        for key, value in fields.items():
            source += f"  definition result.{key} equals {value}\n"
        with tempfile.TemporaryDirectory() as tmp:
            probe = Path(tmp) / "probe.catala_en.md"
            probe.write_text(source + "```\n", encoding="utf-8")
            result = subprocess.run(["catala", "interpret", "--no-stdlib", "--color=never", "--scope=Probe", str(probe)],
                                    capture_output=True, text=True, timeout=30, cwd=tmp)
        output = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0, output)
        self.assertIn("Assertion failed", output)
        self.assertIn("assertion " + assertion, output)

    def test_art37(self):
        for base, change, charge, expected in (
                ("$1.00", "$201.00", "$200.00", "charge_increase <= resulting_charge"),
                ("-$1.00", "$1.00", "$200.00", "base_increase >= $0.00"),
                ("$0.00", "-$1.00", "$200.00", "charge_increase >= $0.00"),
                ("$0.00", "$0.00", "-$1.00", "resulting_charge >= $0.00")):
            with self.subTest(expected):
                self.reject("Madrid_charge_adjustment", "MadridChargeAdjustment",
                            dict(article_32_or_33="true", base_increase=base, charge_increase=change,
                                 resulting_charge=charge), expected)

    def test_art28(self):
        for transfer, creation, assignment, security, expected in (
                (True, False, False, True, "not security_right"),
                (False, False, False, True, "not security_right"),
                (True, True, False, False, "not (property_transfer"),
                (True, False, True, False, "not (property_transfer"),
                (False, True, True, False, "not (right_creation")):
            with self.subTest(transfer=transfer, creation=creation, assignment=assignment, security=security):
                inputs = dict(property_transfer=transfer, right_creation=creation, right_assignment=assignment,
                              security_right=security, special_regime=False)
                self.reject("Madrid_property_general_rate", "MadridPropertyGeneralRate",
                            {k: str(v).lower() for k, v in inputs.items()}, expected)
