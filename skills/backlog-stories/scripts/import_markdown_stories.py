#!/usr/bin/env python3
"""Import a markdown story checklist (e.g. TASKS.md) into Backlog.md tasks.

Format read:
  ## Phase N: Name (PRD §x.y)
  - [ ] **Members can do the thing.** One or two sentences.
    *Built so far:* optional note            (for [~] items)
    - Done when: first check; second check; third check.

Usage: import_markdown_stories.py FILE [--core-max-phase 7] [--dry-run] [--skip-existing]
Run from the repo's main checkout (where `backlog/` lives).
"""
import argparse, json, re, subprocess, sys


def parse(path):
    lines = open(path).read().split('\n')
    stories, phase, cur = [], None, None

    def flush():
        if cur:
            stories.append(cur)

    for line in lines:
        m = re.match(r'^## Phase (\d+): (.*?)\s*(\((PRD [^)]*|[^)]*§[^)]*)\))?\s*$', line)
        if m:
            flush(); cur = None
            phase = {'num': int(m.group(1)), 'name': m.group(2), 'spec': m.group(4)}
            continue
        if line.startswith('#') or line.startswith('---') or (line and not line.startswith(' ') and not line.startswith('- [')):
            flush(); cur = None
            continue
        m = re.match(r'^- \[( |x|~)\] (.*)$', line)
        if m and phase:
            flush()
            cur = {'phase': phase, 'state': m.group(1), 'lines': [m.group(2)], 'subs': []}
            continue
        if cur is None:
            continue
        if re.match(r'^  - ', line):
            cur['subs'].append(line[4:].strip())
        elif re.match(r'^    \S', line) and cur['subs']:
            cur['subs'][-1] += ' ' + line.strip()
        elif re.match(r'^  \S', line):
            cur['lines'].append(line.strip())
    flush()

    out = []
    for s in stories:
        text = ' '.join(s['lines'])
        marker = None
        mm = re.search(r'\s*\*\((in progress|BLOCKED)[^)]*\)\*', text)
        if mm:
            marker = mm.group(0).strip()
            text = text.replace(mm.group(0), '')
        built = None
        mb = re.search(r'\*Built so far:\*\s*(.*)$', text)
        if mb:
            built = mb.group(1).strip()
            text = text[:mb.start()].strip()
        mt = re.match(r'^\*\*(.+?)\*\*\s*(.*)$', text)
        title, body = (mt.group(1), mt.group(2)) if mt else (text, '')
        acs, other = [], []
        for sub in s['subs']:
            if sub.lower().startswith('done when:'):
                acs += [c.strip().rstrip('.') for c in sub[len('done when:'):].split(';') if c.strip()]
            else:
                other.append(sub)
        p = s['phase']
        desc = body.strip()
        desc += f"\n\nSpec: {p['spec']} (Phase {p['num']}: {p['name']})." if p['spec'] else f"\n\nPhase {p['num']}: {p['name']}."
        for o in other:
            desc += f"\n\n{o}"
        if built:
            desc += f"\n\n*Built so far:* {built}"
        status = {'x': 'Done', ' ': 'To Do', '~': 'To Do'}[s['state']]
        if marker:
            status = 'In Progress'
            desc += f"\n\n{marker}"
        out.append({'phase': p['num'], 'title': title.strip().rstrip('.'),
                    'desc': desc.strip(), 'acs': acs, 'status': status})
    return out


def existing_titles():
    r = subprocess.run(['backlog', 'task', 'list', '--json'], capture_output=True, text=True)
    try:
        data = json.loads(r.stdout)
    except json.JSONDecodeError:
        return set()
    items = data if isinstance(data, list) else data.get('tasks', [])
    return {t.get('title', '') for t in items}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file')
    ap.add_argument('--core-max-phase', type=int, default=None,
                    help='phases <= this get label "core" and priority high; others "backlog"')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--skip-existing', action='store_true', help='skip titles already in Backlog.md')
    a = ap.parse_args()

    stories = parse(a.file)
    skip = existing_titles() if a.skip_existing else set()
    made = 0
    for s in stories:
        if s['title'] in skip:
            continue
        core = a.core_max_phase is not None and s['phase'] <= a.core_max_phase
        labels = (['core'] if core else ['backlog'] if a.core_max_phase is not None else []) + [f"phase-{s['phase']}"]
        cmd = ['backlog', 'task', 'create', s['title'], '-d', s['desc'], '-l', ','.join(labels), '--plain']
        if core:
            cmd += ['--priority', 'high']
        for ac in s['acs']:
            cmd += ['--ac', ac]
        if a.dry_run:
            print(f"[{s['status']}] phase {s['phase']}: {s['title']} ({len(s['acs'])} ACs)")
            continue
        r = subprocess.run(cmd, capture_output=True, text=True)
        m = re.search(r'Created task TASK-(\d+)', r.stdout)
        if not m:
            sys.exit(f"create failed for {s['title']!r}: {r.stdout}{r.stderr}")
        tid = m.group(1)
        if s['status'] != 'To Do':
            e = ['backlog', 'task', 'edit', tid, '-s', s['status'], '--plain']
            if s['status'] == 'Done':
                for i in range(len(s['acs'])):
                    e += ['--check-ac', str(i + 1)]
            r = subprocess.run(e, capture_output=True, text=True)
            if 'Updated' not in r.stdout:
                sys.exit(f"status update failed for TASK-{tid}: {r.stdout}{r.stderr}")
        made += 1
        print(f"TASK-{tid} [{s['status']}] {s['title']}")
    print(f"{len(stories)} stories parsed, {made} created" + (' (dry run)' if a.dry_run else ''))


if __name__ == '__main__':
    main()
