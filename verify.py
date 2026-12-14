"""Offline verification of the published Lingxi AI Assistant WebVoyager records."""
import base64
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def read(path):
    return json.loads(path.read_bytes())

def sha(data):
    return hashlib.sha256(data).hexdigest()

def digest(obj):
    return sha(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode())

def check(test, label):
    if not test:
        raise ValueError(str(label))

def main():
    inventory = read(ROOT / "evidence-lineage.json")
    index = {item["path"]: item for item in inventory}
    files = {f.relative_to(ROOT).as_posix() for d in ("run", "supplemental")
             for f in (ROOT / d).rglob("*") if f.is_file() and f.name != ".DS_Store"}
    check(len(index) == len(inventory) and set(index) == files, "Evidence inventory")
    for path, entry in index.items():
        check(sha((ROOT / path).read_bytes()) == entry["public_sha256"], path)
        check(bool(entry["redactions"]) == (entry["public_sha256"] != entry["original_sha256"]), path)
    summary = read(ROOT / "summary.json")
    manifest = read(ROOT / "run/manifest.json")
    data = (ROOT / 'WebVoyager_615_tasks_20261214.jsonl').read_bytes()
    check(sha(data) == manifest['dataset_sha256'] == summary['dataset_sha256']
          == 'df41ffdb628fc45df660c4eb4f84204df34f5c1fa85d0a2bf7cd2dbd28d0bf8f', 'Dataset hash')
    tasks = {r['id']: r for r in map(json.loads, data.splitlines())}
    rows = read(ROOT / 'task-results.json')
    check(len(rows) == len(tasks) == len(data.splitlines()) == 615, 'Task count')
    check(list(tasks) == [r['task_id'] for r in rows] == [r['id'] for r in manifest['selected_tasks']], 'Task order')
    events = [json.loads(line) for line in (ROOT / 'run/schedule.jsonl').read_bytes().splitlines()]
    for event in ['dispatch','complete']:
        check(Counter(e['task_id'] for e in events if e['event'] == event) == Counter(tasks.keys()), event)
    counts = Counter()
    sites = defaultdict(Counter)
    retried, supplemental = [], []
    masked = requests = browser_requests = 0
    for row in rows:
        tid = row['task_id']
        directory = ROOT / row['folder']
        run = read(directory / 'run.json')
        check(run['task'] == {k:v.strip() for k,v in tasks[tid].items()}, tid)
        check(run['browser_budget']['allowed_calls'] == row['browser_calls'] <= 100, tid)
        check(row['agent_attempts'] == len(run['lingxi_api_requests']) in (1, 2), tid)
        browser_requests += row['agent_attempts']
        if row['agent_attempts'] == 2:
            retried.append(tid)
            a, b = [ROOT / 'run' / d for d in row['attempt_archives']]
            first, last = read(a/'run.json'), read(b/'run.json')
            check(first['http_status'] == 500 and first['status'] == 'error', tid)
            check(sha((a/'http_error.body').read_bytes()) == first['http_error_sha256'], tid)
            check(first['session_id'] != last['session_id'] == run['session_id'], tid)
            check(first['task'] == last['task'] == run['task'], tid)
            check(last['final_answer'] == run['final_answer'] and last['status'] == run['status'], tid)
        judge = read(directory/'judge.json')
        requests += judge['request_count']
        bundle = read(directory/'judge_input.json')
        check(bundle['task_id'] == judge['task_id'] == tid, tid)
        check(bundle['answer'] == run['final_answer'], tid)
        check(sha((ROOT/'judge_prompt.txt').read_bytes()) == bundle['prompt_sha256'], tid)
        for name, h in bundle['source_files'].items():
            check(index[row['folder']+'/'+name]['original_sha256'] == h, tid)
        messages = bundle['messages']
        check(messages[0]['content'] == (ROOT/'judge_prompt.txt').read_text(encoding='utf-8'), tid)
        content = [{'type':'text','text':messages[-1]['content']}]
        check(bundle['images'], tid)
        for img in bundle['images']:
            png = (directory/img['path']).read_bytes()
            check(sha(png) == img['sha256'], tid)
            url = 'data:image/png;base64,' + base64.b64encode(png).decode()
            content.append({'type':'image_url','image_url':{'url':url,'detail':'high'}})
        redacted = bool(index[row['folder']+'/judge_input.json']['redactions'])
        check(redacted == row['public_input_masked'], tid)
        masked += redacted
        if not redacted:
            check(digest(messages) == bundle['input_sha256'], tid)
        effective = ROOT / row['judge_record']
        if judge['status'] == 'error':
            check(judge['exception_type'] == 'APIConnectionError' and not (directory/'judge_raw_response.json').exists(), tid)
            check(effective.parent == ROOT/'supplemental/tasks'/directory.name, tid)
            supplemental.append(tid)
            for name in ['judge_input.json','judge_request.json','run.json']:
                check(read(directory/name) == read(effective.parent/name), tid)
            judge = read(effective)
            requests += judge['request_count']
        else:
            check(effective == directory/'judge.json', tid)
        check(judge['task_id'] == tid and judge['model'] == summary['judge_model'], tid)
        if run['status'] == 'completed':
            check(judge['status'] == 'completed', tid)
            req = read(effective.parent/'judge_request.json')
            check(req['input_sha256'] == bundle['input_sha256'] == judge['input_sha256'], tid)
            if not redacted:
                messages[-1]['content'] = content
                check(digest(messages) == req['wire_input_sha256'], tid)
            raw = read(effective.parent/'judge_raw_response.json')
            decision = json.loads(raw['choices'][0]['message']['content'], strict=False)
            check(decision == judge['decision'], tid)
            category = decision['verdict']
        else:
            check(judge['status'] == 'skipped' and not run['benchmark_contract']['valid'], tid)
            category = 'run_error'
        check(category == row['category'], tid)
        counts[category] += 1
        sites[tasks[tid]['web_name']][category] += 1
    for site, results in sites.items():
        totals = summary['per_website'][site]
        check(sum(results.values()) == totals['selected'], site)
        check(all(totals[k] == results[k] for k in counts), site)
    check(sorted(retried) == sorted(summary['retried_tasks']) and supplemental == summary['supplemental_judgments'], 'Attempts')
    check(browser_requests == summary['agent_requests'] == 619 and requests == summary['judge_requests'] == 618, 'Request counts')
    check(counts == summary['counts'] and sum(counts.values()) == summary['denominator'] == 615, 'Totals')
    check(counts['success'] == 570 and counts['success']/615 == summary['strict_success_rate'], 'Score')
    print(f"Verified {len(files)} files. {counts['success']}/615 ({counts['success']/615:.2%}).")
    print(f"{len(retried)} browser retries, {len(supplemental)} supplemental judgments, {masked} masked input files.")

if __name__ == '__main__':
    main()
