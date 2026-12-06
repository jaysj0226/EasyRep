"""Verify report table values from previously saved results; no new experiment."""
from pathlib import Path
import json, statistics, math

ROOT=Path(__file__).parent
def read(rel): return json.loads((ROOT/rel).read_text(encoding='utf-8'))

metrics=read('T1_temperature/metrics.json')
assert metrics['synthetic_only'] and metrics['evaluated_cells']==12000
for case in metrics['cases']:
    print(case['id'])
    for method in ['existing','improved']:
        result=case['methods'][method]
        values=[seed['mae_c'] for seed in result['per_seed']]
        assert len(values)==10
        mean,sd=statistics.mean(values),statistics.stdev(values)
        saved=result['summary']['mae_c']
        assert math.isclose(mean,saved['mean'],rel_tol=1e-12,abs_tol=1e-12)
        assert math.isclose(sd,saved['std'],rel_tol=1e-12,abs_tol=1e-12)
        print(f'  {method}: MAE {mean:.3f} ± {sd:.3f} °C; maximum underestimation mean {result["summary"]["max_underestimate_c"]["mean"]:.3f} °C')

saved=read('T3_misting/evaluation_results.json')
assert saved['scope']=='SYNTHETIC_CONDITIONAL_HELD_OUT_EVALUATION_CPU'
profile_b=[x for x in saved['results']['closed_loop'] if x['profile']=='B']
assert len(profile_b)==3
for row in profile_b:
    if row['mode'] in ('threshold','predictive'):
        m=row['metrics_mean']
        print(row['mode'],{k:m[k] for k in ['humidity_out_minutes','pump_on_seconds','temperature_out_minutes']})
scope=read('T3_misting/integration_scope_excerpt.json')
assert not scope['physical_hardware_tested'] and not scope['field_validated']
print('PASS: saved-value aggregation checked. This is not independent physical validation or a model rerun.')
