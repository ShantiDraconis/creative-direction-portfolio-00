# Single-vessel reliability model

Synthetic 90-day observation, 100 assets, 1000 operating hours per asset for illustration. Failures are distinct corrective incidents; downtime is asset-hours, not show cancellation time.

| Asset class | Units | Failures | Downtime h | Repair cost GBP | Failures/1000 asset-hours | MTTR h |
|---|---:|---:|---:|---:|---:|---:|
| Moving lights | 40 | 20 | 60 | 4000 | 0.50 | 3 |
| LED fixtures | 30 | 6 | 12 | 600 | 0.20 | 2 |
| Audio amplifiers | 10 | 4 | 16 | 1200 | 0.40 | 4 |
| Media servers | 5 | 5 | 30 | 2500 | 1.00 | 6 |
| Network switches | 10 | 3 | 6 | 450 | 0.30 | 2 |
| Control consoles | 5 | 2 | 8 | 1000 | 0.40 | 4 |
| Total | 100 | 40 | 132 | 9750 | 0.40 | 3.30 |

Failure rate = incidents / operating asset-hours × 1000. MTTR = corrective downtime / incidents. Illustrative availability = 1 - downtime / exposure = 99.868%, assuming downtime is included in the exposure window. Moving lights account for 50% of incidents; media servers have the highest normalized rate. Prioritize by safety and show impact first, then reliability and cost. Asset availability is not show availability.
