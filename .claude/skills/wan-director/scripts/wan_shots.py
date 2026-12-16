#!/usr/bin/env python3
"""Shot lists for Wan 2.2 (TI2V-5B): check them, then write a render script.

  python3 wan_shots.py check shots.json
  python3 wan_shots.py prompts shots.json
  python3 wan_shots.py render shots.json --wan-dir ~/Wan2.2 [--ckpt DIR] [--chain] [--vram 24|80] [-o render.sh]

Standard library only. The render script runs on a machine with an NVIDIA GPU and the official
Wan 2.2 repo (https://github.com/Wan-Video/Wan2.2); nothing here needs a GPU.
"""
import argparse
import json
import os
import shlex
import sys

FPS = 24            # TI2V-5B renders at 24 fps
MAX_FRAMES = 121    # its trained length, about 5 seconds
SIZES = {'vertical': '704*1280', 'horizontal': '1280*704'}

# Wan 2.2's own cinematic vocabulary (wan/utils/system_prompt.py in the official repo).
VOCAB = {
    'time': ['Day time', 'Night time', 'Dawn time', 'Sunrise time'],
    'light_source': ['Daylight', 'Artificial lighting', 'Moonlight', 'Practical lighting', 'Firelight',
                     'Fluorescent lighting', 'Overcast lighting', 'Sunny lighting'],
    'light_intensity': ['Soft lighting', 'Hard lighting'],
    'color': ['Warm colors', 'Cool colors', 'Mixed colors'],
    'light_angle': ['Top lighting', 'Side lighting', 'Underlighting', 'Edge lighting'],
    'shot_size': ['Extreme close-up shot', 'Close-up shot', 'Medium close-up shot', 'Medium shot',
                  'Medium wide shot', 'Wide shot', 'Extreme wide shot'],
    'angle': ['Over-the-shoulder shot', 'Low angle shot', 'High angle shot', 'Dutch angle shot',
              'Aerial shot', 'Overhead shot'],
    'composition': ['Center composition', 'Balanced composition', 'Right-heavy composition',
                    'Left-heavy composition', 'Symmetrical composition', 'Short-side composition'],
}
ORDER = ['time', 'light_source', 'light_intensity', 'light_angle', 'color', 'shot_size', 'angle', 'composition']
LITERARY = ['atmosphere of', 'sense of', 'feeling of', 'evokes', 'breathtaking', 'stunning', 'mesmerizing',
            'captivating', 'cinematic masterpiece', 'awe-inspiring']


def frames_for(seconds):
    n = 4 * round((float(seconds) * FPS - 1) / 4) + 1  # Wan wants 4n+1 frames: the nearest one
    return max(5, min(MAX_FRAMES, n))


def load(path):
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    if not isinstance(data.get('shots'), list) or not data['shots']:
        sys.exit(f'{path}: needs a non-empty "shots" list')
    return data


def compose(shot):
    """Final English prompt: style first, then the chosen settings, then the description and camera move."""
    s = shot.get('settings') or {}
    tags = [s[k] for k in ORDER if s.get(k)]
    parts = []
    if shot.get('style'):
        parts.append(shot['style'].strip().rstrip('.') + '.')
    if tags:
        parts.append(', '.join(tags) + '.')
    parts.append(shot['description'].strip())
    cam = (shot.get('camera') or '').strip()
    if cam:
        parts.append(cam.rstrip('.') + '.')
    return ' '.join(p for p in parts if p)


def check(data):
    problems, warnings = [], []
    orient = data.get('orientation', 'vertical')
    if orient not in SIZES:
        problems.append(f'orientation must be one of {list(SIZES)}')
    seen = set()
    for i, shot in enumerate(data['shots'], 1):
        sid = shot.get('id') or f'#{i}'
        if sid in seen:
            problems.append(f'{sid}: duplicate id')
        seen.add(sid)
        if not (shot.get('description') or '').strip():
            problems.append(f'{sid}: missing "description"')
            continue
        s = shot.get('settings') or {}
        for key, val in s.items():
            if key not in VOCAB:
                problems.append(f'{sid}: unknown setting "{key}" (use {", ".join(VOCAB)})')
            elif val and val not in VOCAB[key]:
                problems.append(f'{sid}: {key} "{val}" is not in Wan\'s vocabulary: {", ".join(VOCAB[key])}')
        used = [k for k in s if s.get(k)]
        if len(used) > 4:
            warnings.append(f'{sid}: {len(used)} settings; Wan\'s guide picks at most 4 per shot')
        if s.get('angle') and (shot.get('camera') or '').strip():
            warnings.append(f'{sid}: has both an angle and a camera move; Wan\'s guide drops the angle when the camera moves')
        if shot.get('style') and any(w in shot['style'].lower() for w in ('anime', '2d', 'illustration', 'cartoon', 'cel')) and used:
            warnings.append(f'{sid}: a 2D/illustrated style takes no film-lighting settings in Wan\'s guide')
        words = len(compose(shot).split())
        image = shot.get('image')
        if image:
            if not os.path.isfile(os.path.expanduser(image)) and image != '@prev':
                warnings.append(f'{sid}: image {image} not found here (fine if it exists on the render machine)')
            if words > 120:
                warnings.append(f'{sid}: {words} words; for image-to-video keep it short and about motion, not what the image already shows')
        elif not 60 <= words <= 200:
            warnings.append(f'{sid}: {words} words; Wan\'s guide aims for 60-200 for text-to-video')
        low = compose(shot).lower()
        for w in LITERARY:
            if w in low:
                warnings.append(f'{sid}: "{w}" is mood writing; describe what is seen and how it moves instead')
        sec = float(shot.get('seconds', 5))
        if sec * FPS > MAX_FRAMES + 2:
            warnings.append(f'{sid}: {sec}s is longer than one 5s clip; it renders as {frames_for(sec)} frames. Split it into shots.')
    return problems, warnings


def cmd_check(a):
    data = load(a.file)
    problems, warnings = check(data)
    total = sum(frames_for(s.get('seconds', 5)) for s in data['shots']) / FPS
    for p in problems:
        print('FAIL', p)
    for w in warnings:
        print('WARN', w)
    print(f'{len(data["shots"])} shots, about {total:.1f}s at {SIZES.get(data.get("orientation", "vertical"), "?")}, '
          f'{len(problems)} problems, {len(warnings)} warnings')
    sys.exit(1 if problems else 0)


def cmd_prompts(a):
    data = load(a.file)
    for shot in data['shots']:
        print(f'## {shot.get("id")}  ({frames_for(shot.get("seconds", 5))} frames'
              f'{", from image " + shot["image"] if shot.get("image") else ""})')
        print(compose(shot) + '\n')


def cmd_render(a):
    data = load(a.file)
    problems, _ = check(data)
    if problems:
        sys.exit('fix these first:\n  ' + '\n  '.join(problems))
    size = SIZES[data.get('orientation', 'vertical')]

    def shpath(p):  # keep ~ for the render machine's own home folder
        return f'"$HOME/{p[2:]}"' if p.startswith('~/') else shlex.quote(p)

    wan = shpath(a.wan_dir)
    ckpt = shpath(a.ckpt) if a.ckpt else '"$WAN/Wan2.2-TI2V-5B"'
    low_vram = '--offload_model True --convert_model_dtype --t5_cpu' if a.vram < 80 else ''
    seed = int(data.get('seed', 42))
    out_dir = data.get('out_dir', 'shots')
    L = ['#!/usr/bin/env bash',
         f'# {data.get("title", "Wan 2.2 film")}: {len(data["shots"])} shots, written by wan_shots.py',
         'set -euo pipefail',
         f'WAN={wan}', f'CKPT={ckpt}',
         f'OUT="$(pwd)/{out_dir}"', 'mkdir -p "$OUT"',
         'command -v ffmpeg >/dev/null || { echo "ffmpeg is missing"; exit 1; }',
         '[ -f "$WAN/generate.py" ] || { echo "Wan 2.2 repo not found at $WAN"; exit 1; }',
         '[ -d "$CKPT" ] || { echo "Model not found at $CKPT. Download it: huggingface-cli download Wan-AI/Wan2.2-TI2V-5B --local-dir $CKPT"; exit 1; }',
         'cd "$WAN"', '']
    prev = None
    files = []
    for i, shot in enumerate(data['shots']):
        sid = shot.get('id') or f's{i + 1:02d}'
        out = f'"$OUT/{sid}.mp4"'
        image = shot.get('image')
        if image == '@prev' or (a.chain and not image and prev):
            if not prev:
                sys.exit(f'{sid}: "@prev" needs a shot before it')
            L.append(f'ffmpeg -v error -y -sseof -0.1 -i "$OUT/{prev}.mp4" -frames:v 1 -update 1 "$OUT/{prev}-last.png"')
            image_arg = f'--image "$OUT/{prev}-last.png"'
        elif image:
            image_arg = f'--image {shlex.quote(os.path.expanduser(image))}'
        else:
            image_arg = ''
        args = ['python generate.py --task ti2v-5B', f'--size {size}', '--ckpt_dir "$CKPT"', low_vram, image_arg,
                f'--frame_num {frames_for(shot.get("seconds", 5))}', f'--base_seed {seed + i}',
                f'--save_file {out}', f'--prompt {shlex.quote(compose(shot))}']
        L.append(f'echo "== {sid}"')
        L.append(' '.join(x for x in args if x))
        files.append(sid)
        prev = sid
    L += ['', 'cd "$OUT"', ': > list.txt']
    L += [f'echo "file \'{s}.mp4\'" >> list.txt' for s in files]
    final = data.get('final', 'film.mp4')
    L += [f'ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy {shlex.quote(final)}',
          f'echo "done: $OUT/{final}"']
    text = '\n'.join(L) + '\n'
    if a.output:
        with open(a.output, 'w', encoding='utf-8') as f:
            f.write(text)
        os.chmod(a.output, 0o755)
        print(f'wrote {a.output}: {len(files)} shots, {size}, {"chained " if a.chain else ""}seeds from {seed}')
    else:
        sys.stdout.write(text)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    c = sub.add_parser('check'); c.add_argument('file'); c.set_defaults(fn=cmd_check)
    c = sub.add_parser('prompts'); c.add_argument('file'); c.set_defaults(fn=cmd_prompts)
    c = sub.add_parser('render'); c.add_argument('file')
    c.add_argument('--wan-dir', default='~/Wan2.2', help='checkout of github.com/Wan-Video/Wan2.2')
    c.add_argument('--ckpt', help='model folder (default: <wan-dir>/Wan2.2-TI2V-5B)')
    c.add_argument('--chain', action='store_true', help='start each shot from the last frame of the one before')
    c.add_argument('--vram', type=int, default=24, help='GPU memory in GB; under 80 adds the low-memory flags')
    c.add_argument('-o', '--output', help='write the script here instead of printing it')
    c.set_defaults(fn=cmd_render)
    a = p.parse_args()
    a.fn(a)


if __name__ == '__main__':
    main()
