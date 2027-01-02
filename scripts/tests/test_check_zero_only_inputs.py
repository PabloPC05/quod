"""Tests de `scripts/check_zero_only_inputs.py`."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_zero_only_inputs  # noqa: E402

TEST = """
```catala
#[test]
declaration scope Test_{name}:
  output result scope Modulo.Ambito
scope Test_{name}:
  # definition result.premium equals $9.00
  definition result.income equals {income}
  definition result.premium equals {premium}
  definition result.age equals 0
  assertion result.total = $0.00
```
"""


class ZeroOnlyInputsTest(unittest.TestCase):
    def run_with(self, *cases: tuple[str, str]) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "src" / "lirpf" / "tests"
            folder.mkdir(parents=True)
            for index, (income, premium) in enumerate(cases):
                text = TEST.format(name=index, income=income, premium=premium)
                (folder / f"test_{index}.catala_en.md").write_text(text, encoding="utf-8")
            return check_zero_only_inputs.run(Path(tmp))

    def test_reports_input_never_exercised(self) -> None:
        self.assertEqual(
            self.run_with(("$10.00", "$0.00"), ("$0.00", "$0")), ["Modulo.Ambito.premium"]
        )

    def test_one_nonzero_case_is_enough(self) -> None:
        self.assertEqual(self.run_with(("$10.00", "$0.00"), ("$0.00", "$0.01")), [])

    def test_tree_without_sources(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(check_zero_only_inputs.run(Path(tmp)), [])


if __name__ == "__main__":
    unittest.main()
