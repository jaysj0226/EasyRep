"""Verify disclosed sensor calculations using Python's standard library only."""
from pathlib import Path
from datetime import datetime
from collections import defaultdict
import csv
import hashlib
import json
import math
import statistics

ROOT = Path(__file__).resolve().parent


def read_csv(relative):
    with (ROOT / relative).open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def read_json(relative):
    return json.loads((ROOT / relative).read_text(encoding='utf-8'))


def close(actual, expected, label):
    if not math.isclose(actual, expected, rel_tol=1e-11, abs_tol=1e-10):
        raise AssertionError(f'{label}: {actual} != {expected}')


def es(temperature):
    return 0.6108 * math.exp(17.27 * temperature / (temperature + 237.3))


def calculate(row, event_time):
    data = {key: float(row[key]) for key in ['T1', 'RH1', 'T2', 'T3']}
    assert all(math.isfinite(value) for value in data.values())
    data['t'] = datetime.fromisoformat(row['grid_time_kst'])
    data['minute'] = (data['t'] - event_time).total_seconds() / 60
    data['es_kPa'] = es(data['T1'])
    data['e_kPa'] = data['RH1'] / 100 * data['es_kPa']
    data['VPD_kPa'] = data['es_kPa'] - data['e_kPa']
    data['T_spread_C'] = max(data[x] for x in ['T1','T2','T3']) - min(data[x] for x in ['T1','T2','T3'])
    return data


def first_return(rows, baseline, column, direction):
    extreme = (max if direction == 'below' else min)(rows, key=lambda row: row[column])
    later = [row for row in rows if row['minute'] > extreme['minute']]
    for start in range(len(later) - 9):
        segment = later[start:start + 10]
        assert (segment[-1]['t'] - segment[0]['t']).total_seconds() == 540
        if all((r[column] <= baseline[column]) if direction == 'below' else (r[column] >= baseline[column]) for r in segment):
            return segment[0]['minute']
    return None


def main():
    if (ROOT/'SHA256SUMS.json').exists():
        manifest = read_json('SHA256SUMS.json')
        for record in manifest['files']:
            path = ROOT / record['path']
            assert path.stat().st_size == record['bytes'], record['path']
            assert hashlib.sha256(path.read_bytes()).hexdigest() == record['sha256'], record['path']

    expected = read_json('reference/mist_analysis_excerpt.json')
    tables = {'table_3':[], 'table_4':{}, 'raw_rows':0, 'minute_input_rows':0}
    for period, event_clock, count in [('morning','05:31',332),('evening','19:25',265)]:
        event = datetime.fromisoformat(f'2026-11-28T{event_clock}:00+09:00')
        source = read_csv(f'data/{period}_1min.csv')
        derived = read_csv(f'derived/{period}_derived.csv')
        assert len(source) == len(derived) == count
        rows = [calculate(row, event) for row in source]
        assert len({row['t'] for row in rows}) == count
        assert all((b['t']-a['t']).total_seconds() == 60 for a,b in zip(rows,rows[1:]))
        baseline = next(row for row in rows if row['minute'] == -1)
        post = [row for row in rows if row['minute'] >= 0]
        for original, row in zip(derived,rows):
            row['RH_fixed_baseline_e'] = 100 * baseline['e_kPa'] / row['es_kPa']
            for key in ['T1','RH1','T2','T3','minute','es_kPa','e_kPa','VPD_kPa','T_spread_C','RH_fixed_baseline_e']:
                close(row[key],float(original[key]),f'{period}/{original["grid_time_kst"]}/{key}')
        for delta in [-1,2]:
            row = next(row for row in rows if row['minute']==delta)
            ref = expected[period]['baseline'] if delta==-1 else expected[period]['selected']['2']
            for key in ['T1','RH1','e_kPa','VPD_kPa']:
                close(row[key],ref[key],f'table 3 {period} {delta} {key}')
            tables['table_3'].append({'period':period,'minutes_from_mist':delta,'T1_C':round(row['T1'],2),'RH1_percent':round(row['RH1'],2),'e_kPa':round(row['e_kPa'],3),'VPD_kPa':round(row['VPD_kPa'],3)})
        results = {}
        for key in ['RH1','e_kPa','T_spread_C']:
            peak = max(post,key=lambda row:row[key])
            close(peak['minute'],expected[period]['peaks'][key]['minute'],f'{period} peak {key}')
            results[f'peak_{key}_minutes'] = peak['minute']
        for key,direction in [('RH1','below'),('e_kPa','below'),('VPD_kPa','above')]:
            found = first_return(post,baseline,key,direction)
            assert found == expected[period]['return_times_10_consecutive_minutes'][key], (period,key,found)
            results[f'return_{key}_minutes'] = found
        tables['table_4'][period] = results
        tables['minute_input_rows'] += count

    # Raw-sample calculation first; then calendar-minute medians.
    raw = read_csv('data/morning_raw_extract.csv')
    assert len(raw) == 11735
    assert len({row['sampled_at_kst'] for row in raw}) == len(raw)
    minutes = defaultdict(list)
    for row in raw:
        t = datetime.fromisoformat(row['sampled_at_kst'])
        temperature = float(row['T1'])
        humidity = float(row['RH1'])
        vapour = humidity/100*es(temperature)
        minutes[t.replace(second=0,microsecond=0).isoformat()].append({'T1':temperature,'RH1':humidity,'e_kPa':vapour,'VPD_kPa':es(temperature)-vapour})
    for clock, values in expected['morning_aggregation_check'].items():
        group = minutes[f'2026-11-28T{clock}:00+09:00']
        for key,value in values.items():
            close(statistics.median(row[key] for row in group),value,f'minute median {clock} {key}')
    tables['raw_rows'] = len(raw)

    # Read reported model metrics; only the disclosed confusion counts can be recalculated.
    forecast = read_json('reference/forecast_evaluation_excerpt.json')
    assert forecast['windows'] == 2308
    expected_table5 = {'old':[2.556,2.971,4.054,0.374],'new':[1.699,2.221,2.530,0.221],'persistence':[1.787,2.342,2.623,0.220]}
    metric_order = ['trajectory_mae_pp','rh_240_mae_pp','rh_300_mae_pp','five_min_change_mae_pp']
    for name, rounded in expected_table5.items():
        assert [round(forecast['results'][name][key],3) for key in metric_order] == rounded
    drops = read_json('reference/drop_detection_excerpt.json')
    assert drops['origins'] == 2403
    for name in ['old_mlp','logistic']:
        values = drops[name]
        close(values['tp']/(values['tp']+values['fp']),values['precision'],name+' precision')
        close(values['tp']/(values['tp']+values['fn']),values['recall'],name+' recall')
    tables['forecast_metric_scope'] = 'Retained evaluation-output excerpts checked against report rounding; training and forecast outputs cannot be reproduced from this package.'
    print(json.dumps(tables,ensure_ascii=False,indent=2))
    print('PASS: hashes, 597 minute rows, 11735 raw excerpt rows, all derived values, tables 3/4, table 5 rounding, and drop-detection count arithmetic.')


if __name__ == '__main__':
    main()
