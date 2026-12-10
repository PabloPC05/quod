import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import orchestrate_phase3  # noqa: E402


class OrchestratePhase3Test(unittest.TestCase):
    def test_backlog_cargable_y_sin_colisiones_en_tandas(self):
        data = orchestrate_phase3.load_backlog()
        self.assertEqual([t["id"] for t in data["tickets"]], ["F3-01", "F3-02", "F3-03", "F3-04", "F3-05"])
        self.assertEqual(orchestrate_phase3.check_batch_disjoint(data), [])

    def test_detecta_colision_de_prefijo_y_exacta(self):
        fake = {
            "tickets": [
                {"id": "A", "batch": "F3-A", "allowed_files": ["sources/ccaa/", "flake.nix"]},
                {"id": "B", "batch": "F3-A", "allowed_files": ["sources/ccaa/madrid.md"]},
            ]
        }
        errs = orchestrate_phase3.check_batch_disjoint(fake)
        self.assertEqual(len(errs), 1)
        self.assertIn("Colisión en F3-A", errs[0])

    def test_prompt_incluye_archivos_exclusivos_y_decisiones(self):
        data = orchestrate_phase3.load_backlog()
        ticket = orchestrate_phase3.find_ticket(data, "F3-01")
        prompt = orchestrate_phase3.build_prompt(data, ticket)
        self.assertIn("cache-nix-action", prompt)
        self.assertIn("verify-scope F3-01", prompt)
        self.assertIn(".github/workflows/ci.yml", prompt)


if __name__ == "__main__":
    unittest.main()
