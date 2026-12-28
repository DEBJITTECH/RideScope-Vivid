"""Check report references without opening Power BI Desktop."""
import json
from pathlib import Path

root = Path('RideScope.Report/definition')
pages = json.loads((root/'pages/pages.json').read_text())['pageOrder']
model = json.loads(Path('powerbi/model.template.json').read_text(encoding='utf8'))
table = model['model']['tables'][0]
fields = {x['name'] for x in table['columns'] + table['measures']}
assert len(pages) == len(set(pages)) == 6
for page in pages:
    folder = root/'pages'/page
    assert json.loads((folder/'page.json').read_text())['name'] == page
    visuals = list(folder.glob('visuals/*/visual.json'))
    assert len(visuals) == 11
    for path in visuals:
        query = json.loads(path.read_text())['visual']['query']['queryState']
        for role in query.values():
            for projection in role['projections']:
                field = next(iter(projection['field'].values()))
                assert field['Property'] in fields, path
assert 'LOCAL_CSV_PATH' in json.dumps(model)
assert 'base64,' not in Path('dashboard/template.html').read_text(encoding='utf8')
print('6 pages, 66 visuals and portable model verified')
