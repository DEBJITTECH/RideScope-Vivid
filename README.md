# RideScope Vivid

[![Demo checks](https://github.com/DEBJITTECH/RideScope-Vivid/actions/workflows/checks.yml/badge.svg)](https://github.com/DEBJITTECH/RideScope-Vivid/actions/workflows/checks.yml) · [MIT](LICENSE) · [Security](SECURITY.md) · [Credits](THIRD_PARTY_NOTICES.md)

**Which bookings turn into completed rides, and where does demand go unmet?** Explore six linked views using Power BI Desktop or an offline HTML dashboard. Python prepares trip records and checks the reported totals against SQL.

![Synthetic demo summary and completed rides by month](docs/overview.svg)

## 1. Run the offline demo

Install Git and Python 3.11 or newer. The core build uses only the standard library. Run these commands in a terminal. On macOS or Linux use `python3` if needed.

```sh
git clone https://github.com/DEBJITTECH/RideScope-Vivid.git
cd RideScope-Vivid
python build.py --demo
```

Open **RideScope_Vivid.html** in a browser. It works offline. Each build replaces the generated data, results, HTML and local model. Use separate checkouts for separate datasets.

| Check | Expected synthetic result |
|---|---:|
| Total requests | 12,000 |
| Completed rides | 8,104 |
| Completion rate | 67.5% |
| Completed booking value | ₹26,44,350 |
| Riders with a completed ride | 4,628 |

Select **Auto** in Vehicles. Expect 2,956 requests and 1,964 completions. Reset, open Demand and check the peak hour at 18:00. These are simulated patterns created by [demo.py](demo.py). They are not claims about a real operator.

## 2. Open the Power BI project

1. On Windows, run the demo first. It resolves your local CSV path in an ignored model file.
2. Review [design.ps1](design.ps1), then run `./design.ps1` in PowerShell on Windows from the repository root. This draws the original taxi artwork and six page backgrounds locally. Follow your device's script policy.
3. In Power BI Desktop with project support, open **RideScope_Vivid.pbip**. Choose **Home → Refresh**. The first load can show blank cards until the import finishes.
4. Compare Overview against the table above. Use **Save As → Power BI file** to create a private PBIX. If you move the folder, close Desktop and rerun `python powerbi.py` from the repository root. This regenerates the model from [its template](powerbi/model.template.json), so preserve any local model edits first.

| Page | Question to explore |
|---|---|
| Overview | How do monthly completions and quarterly booking value change? |
| Vehicles | Which vehicles contribute the most value and distance? |
| Booking value | How do payment methods and vehicles compare? |
| Cancellations | How many rides were cancelled, and for what reasons? |
| Riders | How many customers completed one, two or at least three trips? |
| Demand | Where and when did people request rides? |

The HTML edition adds a weekday heatmap, CSV export and shared filters. Power BI uses page-specific slicers. The taxi is decorative.

## 3. Understand the metrics

Each row represents a request. An ID can repeat, so the workbook importer records distinct source IDs and exact duplicates in `data/audit.json` without silently dropping rows. Verify the audit before interpreting a new workbook.

- Completion rate divides completed requests by all selected requests. Lost requests include driver and customer cancellations, incomplete trips and requests with no driver.
- Booking value and distance include completed trips only. Booking value measures gross fares, with no estimate of platform earnings.
- Active riders completed at least one ride in the selection. A single ride in a period does not establish a first-ever trip.
- Payment is missing for many lost requests. Filtering by payment can make the completion rate appear higher.

See [DAX measures](Measures.dax), [SQL queries](sql/analysis.sql) and [validation](validate.py). The CSV feeds Power BI and the browser separately. SQLite runs in memory for cross-checks.

## 4. Test and reproduce

After building the demo, run the following with Python and Node.js 22+.

```sh
python validate.py
python check_report.py
node test.cjs
```

The nine numbered result files correspond to the statements in [analysis.sql](sql/analysis.sql) in order. The tests cover totals, field references, vehicle and payment filters, quarterly grouping and empty results. They do not render Power BI Desktop.

**Optional PostgreSQL** — With a fresh database named `ridescope` and a non-admin role allowed to create a schema, run `psql -X -d ridescope -f sql/postgres.sql` from the root. The transaction imports the CSV and runs the analysis. Repeating the import into a populated table can fail on duplicate keys. PostgreSQL is an independent analysis option.

## 5. Use the tutorial workbook privately

Only if you have permission, obtain the original workbook from the [tutorial resources](THIRD_PARTY_NOTICES.md). Keep it outside this repository. Use the original 19-column Sheet1 layout with Excel dates, times and shared strings.

```sh
python build.py --workbook "/path/to/uber.xlsx"
```

Repeat the refresh step. The demo-specific numbers and Node tests apply only to demo mode. Generated files can contain individual trip details. **Keep the workbook, generated HTML, CSV files, Power BI exports and caches private.**

## License and contributions

Original code and artwork are available under the [MIT license](LICENSE). Third-party assets and tutorial data are excluded. Read [credits](THIRD_PARTY_NOTICES.md), [contribution steps](CONTRIBUTING.md) and [security guidance](SECURITY.md).

Maintained by [Debjit Dhal](https://github.com/DEBJITTECH).
