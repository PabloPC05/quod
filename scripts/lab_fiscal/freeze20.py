from raw20 import root,contracts,metadata,digest
import json
result=[]
for u,article in contracts():
    m=metadata(u)
    result.append(dict(id=u["id"],catala_metadata=m,catala_metadata_sha256=digest(m.encode()),article_and_dependencies_sha256=digest(article.encode()),edge_classes_strict=True))
assert len({r["id"] for r in result})==20
(root/"freeze.json").write_text(json.dumps(dict(public_sha256=digest((root/"public.json").read_bytes()),tickets=result),indent=2)+"\n")
