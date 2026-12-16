#!/usr/bin/env python3
"""Find new and rising Claude skills, plugins and MCP servers on GitHub, minus what is already installed.

  python3 scout.py [--topics video,motion,genai,youtube,design,audio] [--days 120] [--min-stars 30] [--top 40]
                   [--project .] [--extra "query one" --extra "query two"] [--json]

Runs GitHub repository searches per topic (through `gh api` when gh is logged in, else the REST API with
$GITHUB_TOKEN if set, else anonymously, which allows few searches), keeps repos pushed in the last --days with at
least --min-stars, drops what the project already has (marketplaces and plugins in .claude/settings.json, source
URLs and folder names under .claude/skills, repos named in .claude/SKILLS.md) and prints a ranked table.
It only reads public metadata: vet every pick with reel-to-skills/reference/vetting.md before adding it.
"""
import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request

TOPICS = {
    'video': ['claude skill video editing', 'claude code video editor skill', 'agent skill ffmpeg video',
              'claude skill shorts clipping captions', 'mcp server video editing'],
    'motion': ['remotion skill claude', 'hyperframes skill', 'motion graphics claude skill', 'manim claude skill',
               'motion canvas agent', 'blender mcp', 'gsap video agent skill', 'kinetic typography skill'],
    'genai': ['comfyui mcp', 'wan2.2 skill', 'ltx video agent', 'claude skill image generation local',
              'mcp server text to video', 'hunyuan video skill'],
    'audio': ['tts mcp server', 'claude skill voiceover', 'music generation mcp', 'sound effects agent skill'],
    'youtube': ['youtube claude skill', 'youtube mcp server', 'youtube analytics mcp', 'faceless youtube agent',
                'youtube transcript mcp'],
    'design': ['claude skill design', 'thumbnail design skill', 'claude code frontend design skill',
               'agent skill brand kit', 'figma mcp'],
}


def installed(project):
    have = set()
    sp = os.path.join(project, '.claude', 'settings.json')
    if os.path.isfile(sp):
        s = json.load(open(sp, encoding='utf-8'))
        for m in (s.get('extraKnownMarketplaces') or {}).values():
            repo = (m.get('source') or {}).get('repo')
            if repo:
                have.add(repo.lower())
    md = os.path.join(project, '.claude', 'SKILLS.md')
    if os.path.isfile(md):
        have |= {r.lower().rstrip('.') for r in re.findall(r'github\.com/([\w.-]+/[\w.-]+)', open(md, encoding='utf-8').read())}
    sk = os.path.join(project, '.claude', 'skills')
    names = set()
    if os.path.isdir(sk):
        for d in os.listdir(sk):
            names.add(d.lower())
            f = os.path.join(sk, d, 'SKILL.md')
            if os.path.isfile(f):
                have |= {r.lower() for r in re.findall(r'github\.com/([\w.-]+/[\w.-]+)', open(f, encoding='utf-8', errors='ignore').read(4000))}
    return have, names


def search(q, per_page):
    params = {'q': q, 'sort': 'stars', 'order': 'desc', 'per_page': str(per_page)}
    if shutil.which('gh'):
        r = subprocess.run(['gh', 'api', '-X', 'GET', 'search/repositories'] +
                           sum((['-f', f'{k}={v}'] for k, v in params.items()), []), capture_output=True, text=True)
        if r.returncode == 0:
            return json.loads(r.stdout).get('items', [])
    req = urllib.request.Request('https://api.github.com/search/repositories?' + urllib.parse.urlencode(params),
                                 headers={'Accept': 'application/vnd.github+json'})
    if os.environ.get('GITHUB_TOKEN'):
        req.add_header('Authorization', f'Bearer {os.environ["GITHUB_TOKEN"]}')
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp).get('items', [])
    except Exception as e:
        print(f'  search failed for "{q}": {e}', file=sys.stderr)
        return []


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--topics', default=','.join(TOPICS))
    p.add_argument('--extra', action='append', default=[], help='an extra search query (repeatable)')
    p.add_argument('--days', type=int, default=120)
    p.add_argument('--min-stars', type=int, default=30)
    p.add_argument('--top', type=int, default=40)
    p.add_argument('--per-query', type=int, default=15)
    p.add_argument('--pause', type=float, default=7, help='seconds between searches (GitHub rate limit)')
    p.add_argument('--project', default='.')
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    queries = [(t, q) for t in a.topics.split(',') if t in TOPICS for q in TOPICS[t]] + [('extra', q) for q in a.extra]
    if not queries:
        sys.exit(f'no queries: topics are {", ".join(TOPICS)}')
    have, names = installed(a.project)
    since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=a.days)
    found = {}
    for i, (topic, q) in enumerate(queries):
        if i:
            time.sleep(a.pause)
        print(f'  [{i + 1}/{len(queries)}] {q}', file=sys.stderr)
        for it in search(q, a.per_query):
            name = it['full_name']
            pushed = dt.datetime.fromisoformat(it['pushed_at'].replace('Z', '+00:00'))
            if it.get('fork') or it.get('archived') or it['stargazers_count'] < a.min_stars or pushed < since:
                continue
            key = name.lower()
            row = found.setdefault(key, {'repo': name, 'stars': it['stargazers_count'], 'pushed': it['pushed_at'][:10],
                                         'created': it['created_at'][:10], 'license': (it.get('license') or {}).get('spdx_id') or 'none',
                                         'description': (it.get('description') or '')[:150], 'topics': set(),
                                         'installed': key in have or it['name'].lower() in names})
            row['topics'].add(topic)
    rows = sorted(found.values(), key=lambda r: (r['installed'], -r['stars']))
    new = [r for r in rows if not r['installed']][:a.top]
    if a.json:
        print(json.dumps([dict(r, topics=sorted(r['topics'])) for r in new], indent=1))
        return
    print(f'{len(new)} new candidates (of {len(rows)} found, {sum(r["installed"] for r in rows)} already installed), '
          f'pushed since {since.date()}, >= {a.min_stars} stars\n')
    print('| repo | stars | pushed | created | licence | topics | description |\n|---|---|---|---|---|---|---|')
    for r in new:
        lic = r['license'] + (' (no licence: link only)' if r['license'] in ('none', 'NOASSERTION') else '')
        print(f'| {r["repo"]} | {r["stars"]} | {r["pushed"]} | {r["created"]} | {lic} | {",".join(sorted(r["topics"]))} | '
              f'{r["description"].replace("|", "/")} |')


if __name__ == '__main__':
    main()
