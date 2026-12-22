"""Check the sole complete rule against its two exhaustive authority classes."""
import os,random,sys
from pathlib import Path
build=Path("_build").resolve()
sys.path[:0]=[str(build/"libcatala/python"),str(build/"src/full20/tests/python")]
from test_raw_fine.Raw_fine import Money,RawFineIn,raw_fine

def test_authority():
    assert os.environ["QUOD_FUZZ_PROFILE"]=="fast"
    rng=random.Random(78)
    for _ in range(200):
        cents=rng.randrange(30050607)
        value=raw_fine(RawFineIn(fine_amount_in=Money(cents)))
        assert bool(value.council)==(cents>15025303)
        assert bool(value.executive_body)!=bool(value.council)
