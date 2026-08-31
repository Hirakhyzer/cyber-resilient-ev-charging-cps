#!/usr/bin/env python3
import json
from pathlib import Path
import matplotlib.pyplot as plt
from evcps.simulation import Scenario, run_simulation

out = Path('results/demo'); out.mkdir(parents=True, exist_ok=True)
res = run_simulation(Scenario('demo'))
(out/'summary.json').write_text(json.dumps(res['summary'], indent=2))
steps=[r['step'] for r in res['logs']]; power=[r['station_power_kw'] for r in res['logs']]; score=[r['max_anomaly_score'] for r in res['logs']]
plt.figure(); plt.plot(steps,power); plt.xlabel('Step'); plt.ylabel('Station power (kW)'); plt.title('EV charging hub power'); plt.tight_layout(); plt.savefig(out/'station_power.png', dpi=160); plt.close()
plt.figure(); plt.plot(steps,score); plt.xlabel('Step'); plt.ylabel('Anomaly score'); plt.title('Cyber-physical anomaly score'); plt.tight_layout(); plt.savefig(out/'anomaly_score.png', dpi=160); plt.close()
print(json.dumps(res['summary'], indent=2))
