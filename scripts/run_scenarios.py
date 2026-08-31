#!/usr/bin/env python3
import csv, json
from pathlib import Path
from evcps.simulation import benchmark_scenarios, run_simulation
out=Path('results/benchmark'); out.mkdir(parents=True, exist_ok=True)
rows=[]
for s in benchmark_scenarios():
    summary=run_simulation(s)['summary']; rows.append(summary); print(s.name, json.dumps(summary['cyber']))
(out/'summaries.json').write_text(json.dumps(rows, indent=2))
with (out/'benchmark.csv').open('w', newline='') as f:
    w=csv.writer(f); w.writerow(['scenario','precision','recall','f1','fpr','service_resilience','peak_kw','ens_kwh','recovery_steps'])
    for r in rows:
        c=r['cyber']; w.writerow([r['scenario'],c['precision'],c['recall'],c['f1'],c['fpr'],r['service_resilience'],r['peak_station_power_kw'],r['energy_not_served_kwh'],r['recovery_steps']])
