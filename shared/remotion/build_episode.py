#!/usr/bin/env python3
"""Bouw een aflevering: props -> Remotion -> pings -> loudnorm + limiter -> filmqc -> contactblad.

Gebruik: python3 build_episode.py <spec.json> <out_dir>
spec = {"name", "props": {...FilmProps...}, "pings": [seconden], "end_bg": {"shot": pad, "t": sec}}
Paden in props zijn relatief t.o.v. LOVEKE_DIR/marketing (public-map van render.sh).
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PING = '/home/claude/loveke/marketing/films/final-call-omni/ping.wav'


def sh(cmd, **kw):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        raise SystemExit(f'FOUT: {cmd}\n{r.stdout}\n{r.stderr}')
    return r.stdout + r.stderr


def main(spec_path, out):
    spec = json.load(open(spec_path))
    os.makedirs(out, exist_ok=True)
    name = spec['name']
    props_path = os.path.join(out, name + '.props.json')
    json.dump(spec['props'], open(props_path, 'w'), indent=1)
    raw = os.path.join(out, name + '.raw.mp4')
    env = dict(os.environ, LOVEKE_DIR='/home/claude/loveke')
    r = subprocess.run(f'./render.sh film {props_path} {raw}', shell=True, cwd=HERE, env=env, capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(raw):
        raise SystemExit('render faalde:\n' + r.stdout[-2000:] + r.stderr[-2000:])
    mix = os.path.join(out, name + '.mix.mov')
    pings = spec.get('pings', [])
    if pings:
        parts = ''.join(f'[p{i}]adelay={int(t*1000)}|{int(t*1000)}[d{i}];' for i, t in enumerate(pings))
        split = f'[1]volume=10,asplit={len(pings)}' + ''.join(f'[p{i}]' for i in range(len(pings))) + ';'
        ins = '[0:a]' + ''.join(f'[d{i}]' for i in range(len(pings)))
        fc = split + parts + f'{ins}amix=inputs={len(pings)+1}:normalize=0[m]'
        sh(f'ffmpeg -v error -y -i {raw} -i {PING} -filter_complex "{fc}" -map 0:v -map "[m]" -c:v copy -c:a pcm_s16le {mix}')
    else:
        sh(f'ffmpeg -v error -y -i {raw} -c:v copy -c:a pcm_s16le {mix}')
    out1 = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', mix, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    d = json.loads(out1[out1.rfind('{'):out1.rfind('}') + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}"
          f":measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true,aresample=192000,"
          "alimiter=limit=0.79:level=false:attack=1:release=50,aresample=48000")
    final = os.path.join(out, name + '.mp4')
    sh(f'ffmpeg -v error -y -i {mix} -af "{ln}" -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest {final}')
    # Haalt lineaire loudnorm het doel niet (pieken), dan een dynamische pas plus limiter.
    chk = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', final, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(json.loads(chk[chk.rfind('{'):chk.rfind('}') + 1])['input_i'])
    if abs(I + 14) > 0.8:
        tmp = final + '.tmp.mp4'
        sh(f'ffmpeg -v error -y -i {mix} -af "loudnorm=I=-14:TP=-2:LRA=11,aresample=192000,alimiter=limit=0.79:level=false:attack=1:release=50,aresample=48000" -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest {tmp}')
        os.replace(tmp, final)
    # Nog steeds naast het doel (limiter na loudnorm drukt het niveau): eenmalig bijstellen met gain + limiter.
    chk = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', final, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(json.loads(chk[chk.rfind('{'):chk.rfind('}') + 1])['input_i'])
    if abs(I + 14) > 0.6:
        tmp = final + '.tmp.mp4'
        sh(f'ffmpeg -v error -y -i {final} -af "volume={-14 - I:.2f}dB,aresample=192000,alimiter=limit=0.79:level=false:attack=1:release=50,aresample=48000" -c:v copy -c:a aac -b:a 192k -ar 48000 {tmp}')
        os.replace(tmp, final)
    qc = subprocess.run(['python3', os.path.join(HERE, 'filmqc.py'), final, props_path], capture_output=True, text=True).stdout
    qc = '\n'.join(l for l in qc.splitlines() if 'waarschuwing' not in l)
    # contactblad 4 fps
    fdir = os.path.join(out, name + '_frames')
    os.makedirs(fdir, exist_ok=True)
    sh(f'rm -f {fdir}/*.jpg; ffmpeg -v error -i {final} -vf fps=4,scale=150:-2 {fdir}/%03d.jpg')
    from PIL import Image, ImageDraw
    fs = sorted(os.listdir(fdir)); w, h = Image.open(os.path.join(fdir, fs[0])).size; c = 12
    m = Image.new('RGB', (w * c, h * ((len(fs) + c - 1) // c))); dr = ImageDraw.Draw(m)
    for i, f in enumerate(fs):
        x, y = (i % c) * w, (i // c) * h
        m.paste(Image.open(os.path.join(fdir, f)), (x, y)); dr.text((x + 3, y + 3), '%.2f' % (i / 4), fill='yellow')
    m.save(os.path.join(out, name + '.sheet.jpg'), quality=78)
    for f in (raw, mix):
        os.remove(f)
    print(f'== {name} ==\n{qc}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
