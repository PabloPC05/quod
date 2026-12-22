"""Post-hoc sensitivity to the two monetary operands in D03. Does not rescore."""
from assess import *

def sensitivity(root):
    out={}
    with tempfile.TemporaryDirectory() as tmp:
        build=Path(tmp)
        (build/"clerk.toml").write_text('[project]\nname = "d20"\n')
        cases=[[b,a,w,(b*99+50)//100] for b,a,w,_ in read(HERE/"oracle.json")["D03"]["cases"]]
        for folder in sorted((root/"D03").iterdir()):
            candidate=folder/"candidate.catala_en.md"
            if not candidate.exists():
                out[folder.name]=None
                continue
            trial=build/"temp"/folder.name
            trial.mkdir(parents=True)
            (trial/candidate.name).write_bytes(candidate.read_bytes())
            result=check(trial,build,cases)
            out[folder.name]={k:v["verified"] for k,v in result.items()}
    return out

if __name__=="__main__":
    print(json.dumps(sensitivity(Path(sys.argv[1])),indent=2))
