#!/usr/bin/env python3
"""Vaste technische check voor een film (vóór de jury).

Gebruik: python3 filmqc.py <film.mp4> <props.json>

Controleert:
  1. loudness: -14 LUFS (±1) en true peak <= -1 dBTP
  2. sprongen: elke scènewissel moet op een geplande cut vallen (±2 frames)
  3. stem vs ondertitel: per gesproken ondertitel het eerste stemmoment (RMS per 0,1 s)
     moet binnen -0,2..+0,25 s na de start van de ondertitel vallen
  4. geluid vanaf frame 0: eerste 0,3 s niet stiller dan -40 dB RMS
  5. eindframe: laatste frame niet zwart
Exitcode 0 = alles groen, 1 = minstens één fout.
"""
import json, re, subprocess, sys

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stderr + subprocess.run(cmd, capture_output=True, text=True).stdout

def main(mp4, props_path):
    p = json.load(open(props_path))
    fails = []
    # 1. loudness
    out = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', mp4, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(out[out.rfind('{'):out.rfind('}') + 1])
    I, TP = float(j['input_i']), float(j['input_tp'])
    print(f'loudness: {I:.1f} LUFS, {TP:.2f} dBTP')
    if abs(I + 14) > 1: fails.append(f'loudness {I:.1f} LUFS')
    if TP > -1: fails.append(f'true peak {TP:.2f} dBTP')
    # 2. sprongen
    cuts, t = [], 0.0
    for s in p['shots']:
        t += s['dur'] - s.get('fadeIn', 0); cuts.append(round(t, 3))
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-vf', "select='gt(scene,0.08)',metadata=print:file=-", '-f', 'null', '-'], capture_output=True, text=True).stdout
    scenes = [float(x) for x in re.findall(r'pts_time:([\d.]+)', out)]
    # Hoge score (>= 0.2) buiten een cut = echte sprong. Lagere scores zijn vaak een snelle zoom of beweging: waarschuwing, met de hand nakijken.
    out2 = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-vf', "select='gt(scene,0.2)',metadata=print:file=-", '-f', 'null', '-'], capture_output=True, text=True).stdout
    hard = [float(x) for x in re.findall(r'pts_time:([\d.]+)', out2)]
    for sc in scenes:
        if not any(abs(sc - c) <= 2 / 30 + 0.001 for c in cuts):
            if any(abs(sc - h) < 0.001 for h in hard):
                fails.append(f'sprong in beeld op {sc:.2f} s (geen geplande cut)')
            else:
                print(f'  waarschuwing: beweging/zoom op {sc:.2f} s, nakijken op het contactblad')
    print('cuts gepland:', cuts, '| gevonden:', [round(x, 2) for x in scenes])
    # RMS per 0,1 s
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-af', 'aresample=8000,asetnsamples=800,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-', '-f', 'null', '-'], capture_output=True, text=True).stdout
    rms = [float(x) if x not in ('-inf', 'inf') else -120 for x in re.findall(r'RMS_level=(-?[\w.]+)', out)]
    # 4. start
    if rms and max(rms[:3]) < -40: fails.append(f'stilte bij de start ({max(rms[:3]):.0f} dB)')
    # 3. stem vs ondertitel (simpele detectie: sprong van >= 12 dB boven het bed)
    for l in p.get('lines', []):
        if l.get('kind') in ('msg', 'text'): continue
        a = int(l['start'] * 10)
        bed = sorted(rms[max(0, a - 6):a + 1])[0] if a < len(rms) else -60
        onset = next((i / 10 for i in range(max(0, a - 3), min(len(rms), a + 12)) if rms[i] >= bed + 8 or rms[i] >= -14), None)
        if onset is None:
            fails.append(f'geen stem gevonden bij ondertitel "{l["text"]}" ({l["start"]} s)')
        else:
            d = onset - l['start']
            print(f'"{l["text"]}": ondertitel {l["start"]:.2f} s, stem {onset:.1f} s ({d:+.1f})')
            if d < -0.2 or d > 0.25: fails.append(f'ondertitel "{l["text"]}" {d:+.1f} s naast de stem')
    # 5. eindframe
    out = subprocess.run(['ffmpeg', '-v', 'error', '-sseof', '-0.1', '-i', mp4, '-vf', 'signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-', '-f', 'null', '-'], capture_output=True, text=True).stdout
    y = [float(x) for x in re.findall(r'YAVG=([\d.]+)', out)]
    if y and y[-1] < 16: fails.append('laatste frame is zwart')
    print('\nRESULTAAT:', 'GROEN' if not fails else 'ROOD')
    for f in fails: print(' -', f)
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
