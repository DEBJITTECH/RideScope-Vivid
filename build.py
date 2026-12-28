"""Run with Python 3.10+ from the repository root."""
import csv, sqlite3, json, sys, zipfile, datetime as dt, xml.etree.ElementTree as ET
from pathlib import Path
import argparse
from demo import generate
P=Path
def extract(path):
    with zipfile.ZipFile(path) as z:
        if sum(f.file_size for f in z.infolist()) > 350_000_000:
            raise ValueError('Workbook exceeds the size limit')
        strings=[''.join(i.itertext()).strip().strip('"') for i in ET.parse(z.open('xl/sharedStrings.xml')).getroot()]
        for _,row in ET.iterparse(z.open('xl/worksheets/sheet1.xml')):
            if not row.tag.endswith('}row'): continue
            a=['']*19
            for c in row:
                if not len(c): continue
                v=c[0].text or ''
                a[ord(c.get('r')[0])-65]=strings[int(v)] if c.get('t')=='s' else v
            row.clear()
            yield a
def clean(path):
    rows=extract(path)
    assert next(rows)[2:5]==['Booking ID','Booking Status','Customer ID']
    customers={}; ids=set(); seen=set(); dup=0
    with open('data/rides.csv','w',newline='',encoding='utf8') as f:
        w=csv.writer(f)
        w.writerow('ride_id ride_date month quarter weekday hour status rider vehicle pickup destination reason fare km driver_rating rider_rating payment'.split())
        for i,a in enumerate(rows,1):
            assert a[2] and a[4]
            ids.add(a[2])
            if tuple(a) in seen: dup+=1
            seen.add(tuple(a))
            d=dt.date(1899,12,30)+dt.timedelta(days=int(float(a[0])))
            hr=round(float(a[1])*86400)//3600%24
            r=customers.setdefault(a[4],f'R{len(customers)+1:06d}')
            w.writerow([i,d,str(d)[:7],f'{d.year} Q{(d.month-1)//3+1}',str(d.weekday()+1)+' '+d.strftime('%a'),hr,a[3],r,*a[5:8],a[9] or a[11] or a[13],*a[14:]])
    print(i,len(ids),dup,len(customers))
    P('data/audit.json').write_text(json.dumps(dict(rows=i,unique_source_ids=len(ids),exact_duplicates=dup,riders=len(customers)),indent=2))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Build a local RideScope report')
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--demo',action='store_true')
    group.add_argument('--workbook',type=P)
    args=parser.parse_args()
    P('data').mkdir(exist_ok=True)
    if args.demo: generate()
    else: clean(args.workbook)
    if P('validate.py').exists(): import validate
    if P('dashboard/template.html').exists():
        with open('data/rides.csv',encoding='utf8') as f:
            reader=csv.reader(f);next(reader)
            data=json.dumps([a[2:] for a in reader],separators=(',',':')).replace('<',r'\u003c')
        P('RideScope_Vivid.html').write_text(P('dashboard/template.html').read_text(encoding='utf8').replace('__MODE__','SYNTHETIC' if args.demo else 'DELHI NCR').replace('__SOURCE__','Synthetic demonstration' if args.demo else 'The Developer training workbook, Sheet1').replace('__ROWS__',data),encoding='utf8')
    if P('powerbi.py').exists(): import powerbi
