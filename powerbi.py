"""Point the Desktop-saved model at the extracted CSV without changing visuals."""
from pathlib import Path
import json
p=Path("RideScope.SemanticModel/model.bim")
model=json.loads(Path("powerbi/model.template.json").read_text(encoding="utf-8-sig"))
path=Path("data/rides.csv").resolve(strict=True)
expr=model["model"]["tables"][0]["partitions"][0]["source"]["expression"]
idx=next(i for i,x in enumerate(expr) if "File.Contents(" in x)
expr[idx]='    Raw = Csv.Document(File.Contents("'+str(path)+'"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),'
p.write_text(json.dumps(model,ensure_ascii=False,indent=2),encoding="utf8")
print("Linked Power BI project to",path)
