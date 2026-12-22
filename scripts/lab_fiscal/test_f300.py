"""Regression checks independent of clerk artefacts."""
import unittest
from tempfile import TemporaryDirectory
from build300 import D, Path, extract, source, sha, root, read

class ClauseTests(unittest.TestCase):
    def test_typed(self):
        for text,kind,unit,number in [
            ("Tipo del 0,40 por 100.","percent","EUR","0.40"),
            ("al menos el veinticinco por ciento","ge","percent_points","25"),
            ("valor de 3.005,06 euros","gt","EUR","3005.06"),
            ("transcurridos 15 días","ge","days","15")]:
            p=dict(kind=kind,unit=unit,value=number,quote=text)
            self.assertEqual(extract(p,["heading",text]),D(number))
            for bad in [text+text,text.replace(" ","_"),""]:
                with self.assertRaises(ValueError):extract(p,["heading",bad])
            with self.assertRaises(ValueError):extract(dict(p,value="999"),["heading",text])

    def test_source_change(self):
        with TemporaryDirectory() as d:
            p=Path(d)/"law"
            p.write_text("article")
            digest=sha(p.read_bytes())
            self.assertEqual(source(p,digest),["article"])
            p.write_text("other")
            source.cache_clear()
            with self.assertRaises(ValueError):source(p,digest)

    def test_frozen_sources(self):
        seen=set()
        for l in "abcdef":
            freeze=read(root/f"freeze_{l}.json")
            public=root/f"public_{l}.json"
            self.assertEqual(sha(public.read_bytes()),freeze["public_sha256"])
            plan=root/f"{l}.json"
            self.assertEqual(sha(plan.read_bytes()),freeze["planner_sha256"])
            for p,u,f in zip(read(plan),read(public)["units"],freeze["tickets"],strict=True):
                self.assertNotIn(u["unit"],seen)
                seen.add(u["unit"])
                self.assertEqual(sha(f["catala_metadata"].encode()),f["catala_metadata_sha256"])
                a,b=u["lines"]
                self.assertEqual(extract(p,source(u["source"],u["source_sha256"])[a-1:b]),D(p["value"]))
        self.assertEqual(len(seen),300)

if __name__=="__main__":unittest.main()
