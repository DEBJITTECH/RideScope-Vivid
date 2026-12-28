"""Generate a repeatable, entirely fictional fleet for portfolio demonstrations."""
from pathlib import Path
from datetime import date, timedelta
from random import Random
import csv
import json


def generate():
    rng = Random(2025)
    count = 12000
    riders = set()
    areas = ['River Park', 'Civic Plaza', 'Museum', 'Central Station',
             'Hill Road', 'Tech Park', 'Old Town', 'West Market']
    vehicle = ['Auto', 'Go Mini', 'Go Sedan', 'Bike', 'Premier Sedan', 'eBike', 'Uber XL']
    reasons = {
        'Completed': [''],
        'Cancelled by Driver': ['Pickup too far', 'Vehicle issue'],
        'Cancelled by Customer': ['Plans changed', 'Wait too long'],
        'Incomplete': ['Route blocked', 'Vehicle issue'],
        'No Driver Found': ['']
    }
    with Path('data/rides.csv').open('w', newline='', encoding='utf8') as f:
        w = csv.writer(f)
        w.writerow('ride_id ride_date month quarter weekday hour status rider vehicle pickup destination reason fare km driver_rating rider_rating payment'.split())
        for i in range(1, count + 1):
            d = date(2025, 1, 1) + timedelta(days=rng.randrange(365))
            hr = rng.choice([*range(24), 8, 9, 17, 18, 18, 19])
            rider = f'R{rng.randrange(6500):06d}'
            riders.add(rider)
            status = rng.choices(list(reasons), [68, 12, 9, 5, 6])[0]
            v = rng.choices(vehicle, [25, 18, 18, 16, 12, 7, 4])[0]
            start, end = rng.sample(areas, 2)
            trip = ['', '', '', '', '']
            if status in ('Completed', 'Incomplete'):
                km = round(rng.uniform(1, 36), 2)
                fare = round(35 + km * [12, 17, 20, 8, 25, 9, 30][vehicle.index(v)])
                trip = [fare, km, rng.randint(30, 50)/10, rng.randint(30, 50)/10,
                        rng.choice(['UPI', 'UPI', 'Cash', 'Credit Card', 'Debit Card'])]
            w.writerow([i, d, str(d)[:7], f'2025 Q{(d.month-1)//3+1}',
                        f'{d.weekday()+1} {d:%a}', hr, status, rider, v, start,
                        end, rng.choice(reasons[status]), *trip])
    audit = dict(rows=count, unique_source_ids=count, exact_duplicates=0,
                 riders=len(riders), synthetic=True)
    Path('data/audit.json').write_text(json.dumps(audit, indent=2), encoding='utf8')
