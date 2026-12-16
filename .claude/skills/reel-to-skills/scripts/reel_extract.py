#!/usr/bin/env python3
"""Turn short videos into things Claude can read: timestamped frame sheets and 16 kHz audio.

  python3 reel_extract.py frames VIDEO [VIDEO ...] --out reels/work [--every 1.5] [--cols 4]
  python3 reel_extract.py zoom VIDEO --at 7.5 --crop 330:200:30:620 [--scale 4] -o code.png
  python3 reel_extract.py still VIDEO --at 7.5 -o frame.png

frames: for each video makes <out>/<name>/sheet_NN.jpg (COLS frames side by side, each stamped with its time),
audio.wav (mono 16 kHz, for reel_transcribe.py) and meta.json. Read the sheets in order with the Read tool.
zoom: one frame at full resolution, cropped (w:h:x:y in source pixels) and enlarged, for small text such as code,
URLs or a GitHub page. still: one full frame. Needs ffmpeg and ffprobe.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys


def need(tool):
    if not shutil.which(tool):
        sys.exit(f'{tool} is missing. Mac: brew install ffmpeg | Ubuntu: sudo apt install ffmpeg | Windows: winget install ffmpeg')


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'failed: {" ".join(cmd[:6])}...\n{r.stderr.strip()[-800:]}')
    return r.stdout


def probe(video):
    out = run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height',
               '-of', 'json', video])
    d = json.loads(out)
    v = next((s for s in d.get('streams', []) if s.get('codec_type') == 'video'), None)
    if not v:
        sys.exit(f'{video}: no video stream')
    return {'duration': float(d['format'].get('duration', 0)), 'width': v['width'], 'height': v['height'],
            'audio': any(s.get('codec_type') == 'audio' for s in d['streams'])}


def slug(path, taken):
    base = re.sub(r'[^A-Za-z0-9_-]+', '-', os.path.splitext(os.path.basename(path))[0]).strip('-')[:40] or 'video'
    name, i = base, 2
    while name in taken:
        name, i = f'{base}-{i}', i + 1
    taken.add(name)
    return name


def cmd_frames(a):
    need('ffmpeg'); need('ffprobe')
    taken, summary = set(), []
    for video in a.videos:
        if not os.path.isfile(video):
            sys.exit(f'not found: {video}')
        m = probe(video)
        name = slug(video, taken)
        d = os.path.join(a.out, name)
        os.makedirs(d, exist_ok=True)
        for f in os.listdir(d):
            if f.startswith('sheet_'):
                os.remove(os.path.join(d, f))
        portrait = m['height'] >= m['width']
        w, h = (360, 640) if portrait else (640, 360)
        stamp = ("drawtext=text='%{pts\\:hms}':x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6")
        vf = f'fps=1/{a.every},scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,'
        r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-vf', vf + stamp + f',tile={a.cols}x1',
                            os.path.join(d, 'sheet_%02d.jpg')], capture_output=True, text=True)
        if r.returncode:  # an ffmpeg without drawtext/fonts: sheets without the time stamp
            run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-vf', vf + f'tile={a.cols}x1', os.path.join(d, 'sheet_%02d.jpg')])
            m['stamped'] = False
        else:
            m['stamped'] = True
        if m['audio']:
            run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-vn', '-ac', '1', '-ar', '16000', os.path.join(d, 'audio.wav')])
        sheets = sorted(f for f in os.listdir(d) if f.startswith('sheet_'))
        m.update(source=os.path.abspath(video), every=a.every, cols=a.cols, sheets=len(sheets))
        with open(os.path.join(d, 'meta.json'), 'w') as f:
            json.dump(m, f, indent=1)
        summary.append(f'{d}: {m["duration"]:.1f}s {m["width"]}x{m["height"]}, {len(sheets)} sheets '
                       f'(each {a.cols} frames, {a.every}s apart){"" if m["stamped"] else ", no time stamps"}'
                       f'{", audio.wav" if m["audio"] else ", NO AUDIO"}')
    print('\n'.join(summary))


def cmd_zoom(a, crop=True):
    need('ffmpeg')
    vf = []
    if crop and a.crop:
        w, h, x, y = a.crop.split(':')
        vf.append(f'crop={w}:{h}:{x}:{y}')
    if crop:
        vf.append(f'scale=iw*{a.scale}:-1:flags=lanczos')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(a.at), '-i', a.video, '-frames:v', '1']
    if vf:
        cmd += ['-vf', ','.join(vf)]
    run(cmd + [a.output])
    print(a.output)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    c = sub.add_parser('frames'); c.add_argument('videos', nargs='+')
    c.add_argument('--out', default='reels/work'); c.add_argument('--every', type=float, default=1.5)
    c.add_argument('--cols', type=int, default=4); c.set_defaults(fn=cmd_frames)
    c = sub.add_parser('zoom'); c.add_argument('video'); c.add_argument('--at', type=float, required=True)
    c.add_argument('--crop', help='w:h:x:y in source pixels'); c.add_argument('--scale', type=float, default=4)
    c.add_argument('-o', '--output', default='zoom.png'); c.set_defaults(fn=cmd_zoom)
    c = sub.add_parser('still'); c.add_argument('video'); c.add_argument('--at', type=float, required=True)
    c.add_argument('-o', '--output', default='still.png'); c.set_defaults(fn=lambda a: cmd_zoom(a, crop=False))
    a = p.parse_args()
    a.fn(a)


if __name__ == '__main__':
    main()
