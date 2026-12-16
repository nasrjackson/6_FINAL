#!/usr/bin/env python3
"""Read the public caption of Instagram reels or posts from Instagram's own embed page, without logging in.

  python3 ig_caption.py URL [URL ...] [--json]

Prints the username and caption for each link. Works when the post is public and its owner allows embedding;
otherwise it says so (private, deleted, embedding turned off). It reads only what Instagram serves publicly to
any website that embeds the post: never log in, change the user agent or use other tricks to get more.
Needs www.instagram.com reachable.
"""
import argparse
import html
import json
import re
import sys
import urllib.request


def shortcode(url):
    m = re.search(r'instagram\.com/(?:[A-Za-z0-9_.]+/)?(?:reel|reels|p|tv)/([A-Za-z0-9_-]+)', url)
    return m.group(1) if m else None


def fetch(code):
    url = f'https://www.instagram.com/p/{code}/embed/captioned/'
    with urllib.request.urlopen(urllib.request.Request(url), timeout=30) as r:
        return r.read().decode('utf-8', 'ignore')


def text(fragment):
    t = re.sub(r'<br\s*/?>', '\n', fragment)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return re.sub(r'[ \t]+', ' ', re.sub(r'\n\s*', '\n', t)).strip()


def caption(url):
    code = shortcode(url)
    if not code:
        return {'url': url, 'ok': False, 'reason': 'not an Instagram reel or post link'}
    try:
        page = fetch(code)
    except Exception as e:
        return {'url': url, 'ok': False, 'reason': f'could not reach Instagram: {e}'}
    m = re.search(r'class="Caption"[^>]*>(.*?)</div>', page, re.S)
    if not m:
        why = ('the post is private, deleted, or its owner turned off embedding'
               if 'may be broken' in page or 'removed' in page else 'no caption on the embed page')
        return {'url': url, 'code': code, 'ok': False, 'reason': why}
    body = m.group(1)
    user = re.search(r'class="CaptionUsername"[^>]*>(.*?)</a>', body, re.S)
    username = text(user.group(1)) if user else None
    body = re.sub(r'<a[^>]*class="CaptionUsername".*?</a>', '', body, flags=re.S)
    body = re.sub(r'<div class="CaptionComments".*', '', body, flags=re.S)
    cap = re.sub(r'\s*View all [\d,]+ comments\s*$', '', text(body))
    return {'url': url, 'code': code, 'ok': True, 'username': username, 'caption': cap}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('urls', nargs='+')
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    results = [caption(u) for u in a.urls]
    if a.json:
        print(json.dumps(results, ensure_ascii=False, indent=1))
    else:
        for r in results:
            print(f'== {r["url"]}')
            print(f'@{r.get("username") or "?"}\n{r["caption"]}\n' if r['ok'] else f'NOT AVAILABLE: {r["reason"]}\n')
    sys.exit(0 if all(r['ok'] for r in results) else 1)


if __name__ == '__main__':
    main()
