"""`scripts/clerk_slot.sh`: como mucho QUOD_CLERK_SLOTS comandos a la vez en la máquina."""

from __future__ import annotations

import os
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "clerk_slot.sh"


class ClerkSlotTest(unittest.TestCase):
    def run_parallel(self, slots: int, jobs: int, seconds: float) -> float:
        with tempfile.TemporaryDirectory() as locks:
            env = dict(os.environ, QUOD_CLERK_SLOTS=str(slots), QUOD_CLERK_LOCK_DIR=locks)
            start = time.monotonic()
            procs = [
                subprocess.Popen([str(SCRIPT), "sleep", str(seconds)], env=env, stderr=subprocess.DEVNULL)
                for _ in range(jobs)
            ]
            codes = [p.wait(timeout=60) for p in procs]
            self.assertEqual(codes, [0] * jobs)
            return time.monotonic() - start

    def test_una_plaza_serializa(self) -> None:
        self.assertGreaterEqual(self.run_parallel(1, 2, 1.0), 2.0)

    def test_dos_plazas_admiten_dos_a_la_vez(self) -> None:
        self.assertLess(self.run_parallel(2, 2, 1.0), 1.9)

    def test_propaga_el_codigo_de_salida(self) -> None:
        with tempfile.TemporaryDirectory() as locks:
            env = dict(os.environ, QUOD_CLERK_LOCK_DIR=locks)
            result = subprocess.run([str(SCRIPT), "sh", "-c", "exit 7"], env=env)
            self.assertEqual(result.returncode, 7)

    def test_sin_flock_en_path_lo_busca_o_falla_sin_esperar(self) -> None:
        # El devShell cacheado puede traer un PATH sin util-linux: nunca debe quedarse en bucle.
        import shutil
        sh = shutil.which("sh")
        coreutils = Path(shutil.which("sleep") or "/bin/sleep").resolve().parent
        with tempfile.TemporaryDirectory() as locks:
            env = {"PATH": str(coreutils), "QUOD_CLERK_LOCK_DIR": locks}
            result = subprocess.run([sh, str(SCRIPT), "true"], env=env, capture_output=True, timeout=20)
        self.assertIn(result.returncode, (0, 127))

    def test_sin_comando_falla(self) -> None:
        result = subprocess.run([str(SCRIPT)], capture_output=True)
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
