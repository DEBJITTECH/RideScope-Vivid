import sqlite3,csv,json
from pathlib import Path
from decimal import Decimal
db=sqlite3.connect(':memory:')
with open('data/rides.csv',encoding='utf8') as f:
    r=csv.reader(f);fields=next(r)
    db.execute('CREATE TABLE rides('+','.join(k+(' NUMERIC' if k in fields[12:16] else ' TEXT') for k in fields)+')')
    rows=[[v or None for v in x] for x in r]
db.executemany('INSERT INTO rides VALUES ('+','.join('?' for _ in fields)+')',rows)
Path('results').mkdir(exist_ok=True)
for i,q in enumerate(Path('sql/analysis.sql').read_text().strip().rstrip(';').split(';')):
    result=db.execute(q)
    values=result.fetchall()
    with open(f'results/{i+1}.csv','w',newline='',encoding='utf8') as f:
        w=csv.writer(f);w.writerow([x[0] for x in result.description]);w.writerows(values)
    print(i+1,values[:3])
    if i==0:
        c=[x for x in rows if x[6]=='Completed']
        assert values[0]==(len(rows),len(c),sum(Decimal(x[12]) for x in c),float(sum(Decimal(x[13]) for x in c)),len(set(x[7] for x in c)))
        assert len(set(x[0] for x in rows))==len(rows)==json.loads(Path('data/audit.json').read_text())['rows']
        assert all(0<=int(x[5])<24 for x in rows)
        assert all(x[14] and x[15] for x in c)
print('Checks passed')
