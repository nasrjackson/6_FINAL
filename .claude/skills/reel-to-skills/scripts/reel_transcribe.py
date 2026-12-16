#!/usr/bin/env python3
"""Speech to text for the audio.wav files reel_extract.py makes, with Whisper large-v3-turbo on the CPU.

  bash setup.sh                                   # once: makes .venv and downloads the model (about 1.6 GB)
  .venv/bin/python reel_transcribe.py reels/work/*/audio.wav [--lang ar] [--model-dir DIR]

Writes transcript.txt next to each audio.wav: the detected language, then one timestamped line per segment.
Arabic, English and about 100 other languages are detected on their own; --lang forces one. A 60 s reel takes
about 15 to 30 s on a laptop CPU.

The model comes from huggingface.co/dropbox-dash/faster-whisper-large-v3-turbo (MIT). Downloads go to
huggingface.co and its CDN (us.aws.cdn.hf.co): a sandbox with a host allowlist needs both.
"""
import argparse
import os
import sys
import time
import urllib.request
import wave

REPO = 'dropbox-dash/faster-whisper-large-v3-turbo'
FILES = ['config.json', 'preprocessor_config.json', 'tokenizer.json', 'vocabulary.json', 'model.bin']
DEFAULT_DIR = os.path.join(os.path.expanduser('~'), '.cache', 'reel-to-skills', 'whisper-large-v3-turbo')


def download(model_dir):
    os.makedirs(model_dir, exist_ok=True)
    for name in FILES:
        path = os.path.join(model_dir, name)
        if os.path.isfile(path) and os.path.getsize(path) > 0:
            continue
        url = f'https://huggingface.co/{REPO}/resolve/main/{name}'
        print(f'downloading {name} ...', flush=True)
        part = path + '.part'
        try:
            with urllib.request.urlopen(url, timeout=60) as r, open(part, 'wb') as f:
                while chunk := r.read(1 << 20):
                    f.write(chunk)
        except Exception as e:
            sys.exit(f'download failed for {url}: {e}\n(a sandbox may need huggingface.co and us.aws.cdn.hf.co allowed)')
        os.replace(part, path)
    print(f'model ready: {model_dir}')


def load_wav(path):
    import numpy as np
    with wave.open(path) as w:
        if w.getsampwidth() != 2 or w.getnchannels() != 1:
            sys.exit(f'{path}: expected mono 16-bit audio (make it with reel_extract.py)')
        data = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
        rate = w.getframerate()
    if rate != 16000:
        sys.exit(f'{path}: expected 16 kHz, got {rate} (make it with reel_extract.py)')
    return data


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('audio', nargs='*')
    p.add_argument('--model-dir', default=os.environ.get('REEL_WHISPER_DIR', DEFAULT_DIR))
    p.add_argument('--lang', help='force a language code (ar, en, ...)')
    p.add_argument('--download-only', action='store_true')
    a = p.parse_args()
    if not all(os.path.isfile(os.path.join(a.model_dir, f)) for f in FILES):
        download(a.model_dir)
    if a.download_only:
        return
    if not a.audio:
        p.error('give at least one audio.wav')
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit('faster-whisper is not installed here: run setup.sh and use its .venv/bin/python')
    model = WhisperModel(a.model_dir, device='cpu', compute_type='int8', cpu_threads=os.cpu_count() or 4)
    for path in a.audio:
        t = time.time()
        segs, info = model.transcribe(load_wav(path), language=a.lang, beam_size=5)
        lines = [f'[{s.start:6.1f}-{s.end:6.1f}] {s.text.strip()}' for s in segs]
        out = os.path.join(os.path.dirname(path), 'transcript.txt')
        with open(out, 'w', encoding='utf-8') as f:
            f.write(f'lang={info.language} p={info.language_probability:.2f}\n' + '\n'.join(lines) + '\n')
        print(f'{out}: {info.language}, {len(lines)} lines, {time.time() - t:.0f}s', flush=True)


if __name__ == '__main__':
    main()
