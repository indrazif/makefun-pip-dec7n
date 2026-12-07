#!/usr/bin/env python3
"""Astral Age, Episode 1: "The Crystal of Veyra".

Builds video.mp4 (1080x1920, 24 fps, 48 s, H.264 + AAC) and keyframes.jpg from
the four original paintings in art/ (made for this entry with an image model).

Eight shots of 6 seconds each. The make.fun sheet samples the video at
(i + 0.5) * duration / 8, so every still lands in the middle of a shot that
really plays: a slow camera move over the painting, drifting star dust,
a title or caption, and a synth-pad score written sample by sample below.

Run on your own machine (needs ffmpeg, ffprobe, Pillow and numpy):
    python3 make_video.py
"""
import math
import os
import subprocess
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
ART = ROOT / "art"
W, H, FPS = 1080, 1920, 24
SHOT = 6.0
FONT_TITLE = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
FONT_CAP = "/usr/share/fonts/truetype/noto/NotoSansDisplay-ExtraBold.ttf"

# (painting, zoom start, zoom end, centre start (x, y), centre end, caption lines)
SHOTS = [
    ("s1.jpg", 1.30, 1.12, (0.47, 0.36), (0.50, 0.42), "TITLE"),
    ("s1.jpg", 2.30, 2.00, (0.33, 0.24), (0.38, 0.26), ["HE CARRIES", "THE LAST STAR"]),
    ("s2.jpg", 1.18, 1.04, (0.46, 0.52), (0.50, 0.50), ["ORYN", "THE STAR-WHALE"]),
    ("s2.jpg", 2.10, 2.35, (0.34, 0.25), (0.30, 0.22), ["PAST THE EDGE", "OF THE NEBULA"]),
    ("s3.jpg", 2.20, 1.95, (0.40, 0.24), (0.42, 0.27), ["THE OBSIDIAN", "ORACLE"]),
    ("s3.jpg", 1.20, 1.04, (0.55, 0.47), (0.50, 0.50), ["WANTS IT", "FOR HERSELF"]),
    ("s4.jpg", 1.25, 1.06, (0.50, 0.36), (0.50, 0.44), ["THE GATE", "OF VEYRA OPENS"]),
    ("s4.jpg", 2.20, 2.60, (0.50, 0.62), (0.50, 0.58), "END"),
]


def ease(t):
    return 0.5 - 0.5 * math.cos(math.pi * t)


def glow_text(base, lines, font_path, size, top, fill_top, fill_bottom, glow):
    """Draw centred lines with an airbrushed chrome gradient and a neon glow."""
    font = ImageFont.truetype(font_path, size)
    layer = Image.new("L", base.size, 0)
    d = ImageDraw.Draw(layer)
    y = top
    boxes = []
    for line in lines:
        x0, y0, x1, y1 = d.textbbox((0, 0), line, font=font)
        x = (W - (x1 - x0)) // 2 - x0
        d.text((x, y - y0), line, font=font, fill=255)
        boxes.append((y, y + (y1 - y0)))
        y += (y1 - y0) + int(size * 0.28)
    halo = layer.filter(ImageFilter.GaussianBlur(size * 0.22))
    base.paste(Image.new("RGB", base.size, glow), (0, 0), halo.point(lambda v: min(255, v * 3)))
    shadow = layer.filter(ImageFilter.GaussianBlur(3))
    base.paste(Image.new("RGB", base.size, (20, 6, 40)), (4, 6), shadow)
    grad = Image.new("RGB", (1, H))
    for yy in range(H):
        t = min(1.0, max(0.0, (yy - top) / max(1, y - top)))
        grad.putpixel((0, yy), tuple(int(a + (b - a) * t) for a, b in zip(fill_top, fill_bottom)))
    base.paste(grad.resize(base.size), (0, 0), layer)


def overlay_for(shot_index):
    """Static text layer (RGBA) for a shot, drawn once."""
    img = Image.new("RGB", (W, H), (0, 0, 0))
    cap = SHOTS[shot_index][5]
    if cap == "TITLE":
        glow_text(img, ["ASTRAL", "AGE"], FONT_TITLE, 210, 120, (255, 246, 210), (255, 120, 220), (255, 60, 200))
        glow_text(img, ["EPISODE 1 · THE CRYSTAL OF VEYRA"], FONT_CAP, 46, 640, (180, 255, 250), (120, 220, 255), (0, 200, 255))
    elif cap == "END":
        glow_text(img, ["TO BE", "CONTINUED"], FONT_TITLE, 150, 150, (255, 246, 210), (255, 120, 220), (255, 60, 200))
        glow_text(img, ["ASTRAL AGE · EPISODE 2 SOON"], FONT_CAP, 50, 560, (180, 255, 250), (120, 220, 255), (0, 200, 255))
    else:
        glow_text(img, cap, FONT_CAP, 104, 150, (255, 250, 225), (255, 150, 230), (200, 40, 255))
    alpha = img.convert("L").point(lambda v: 255 if v > 8 else 0).filter(ImageFilter.GaussianBlur(1))
    rgba = img.convert("RGBA")
    rgba.putalpha(alpha)
    return rgba


def star_dust(rng, n=170):
    return [(rng.random() * W, rng.random() * H, 1.5 + rng.random() * 4.5,
             rng.random() * math.tau, 8 + rng.random() * 30) for _ in range(n)]


def frame(src, shot, k, nframes, dust, over):
    _, z0, z1, c0, c1, _ = shot
    t = ease(k / max(1, nframes - 1))
    z = z0 + (z1 - z0) * t
    cx = (c0[0] + (c1[0] - c0[0]) * t) * src.width
    cy = (c0[1] + (c1[1] - c0[1]) * t) * src.height
    cw, ch = src.width / z, src.height / z
    cx = min(max(cx, cw / 2), src.width - cw / 2)
    cy = min(max(cy, ch / 2), src.height - ch / 2)
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    img = src.resize((W, H), Image.LANCZOS, box=box)
    d = ImageDraw.Draw(img, "RGBA")
    sec = k / FPS
    for x, y, r, ph, sp in dust:
        yy = (y - sp * sec) % H
        a = int(110 + 110 * math.sin(ph + sec * 3.1))
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=(255, 235, 255, a))
    fade_in = min(1.0, sec / 0.6)
    over_a = over.copy()
    if fade_in < 1.0:
        over_a.putalpha(over.getchannel("A").point(lambda v: int(v * fade_in)))
    img.paste(over_a, (0, 0), over_a)
    return img


def write_score(path, seconds):
    """Original synth-pad score: slow detuned chords, shimmer arpeggio, soft swell."""
    sr = 44100
    n = int(seconds * sr)
    t = np.arange(n) / sr
    chords = [(220.0, 261.63, 329.63), (196.0, 246.94, 293.66),
              (174.61, 220.0, 261.63), (196.0, 233.08, 293.66)]
    out = np.zeros(n)
    seg = seconds / 8
    for i in range(8):
        a, b = int(i * seg * sr), int((i + 1) * seg * sr)
        tt = t[a:b] - t[a]
        env = np.minimum(1, tt / 1.2) * np.minimum(1, (seg - tt) / 1.2 + 0.25)
        for f in chords[i % 4]:
            for det in (-0.6, 0.6):
                out[a:b] += 0.06 * env * np.sin(2 * np.pi * (f + det) * tt + 0.3 * np.sin(2 * np.pi * 0.2 * tt))
            out[a:b] += 0.02 * env * np.sin(2 * np.pi * f * 2 * tt)
        notes = [chords[i % 4][j % 3] * 2 for j in range(12)]
        for j, f in enumerate(notes):
            s = a + int(j * seg / 12 * sr)
            m = min(b, s + int(0.9 * sr))
            q = t[s:m] - t[s]
            out[s:m] += 0.035 * np.exp(-q * 3.5) * np.sin(2 * np.pi * f * q)
    lfo = 0.85 + 0.15 * np.sin(2 * np.pi * 0.11 * t)
    out *= lfo * np.minimum(1, t / 1.5) * np.minimum(1, (seconds - t) / 2.0)
    out = out / (np.max(np.abs(out)) + 1e-9) * 0.7
    pcm = (out * 32767).astype("<i2")
    stereo = np.stack([pcm, np.roll(pcm, 330)], axis=1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(stereo.tobytes())


def main():
    rng = np.random.default_rng(1987)
    dust = star_dust(rng)
    per = int(SHOT * FPS)
    total = per * len(SHOTS)
    wav = ROOT / "score.wav"
    write_score(wav, total / FPS)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav),
           "-c:v", "libx264", "-preset", "slow", "-crf", "24", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart",
           str(ROOT / "video.mp4")]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    cache = {}
    for i, shot in enumerate(SHOTS):
        if shot[0] not in cache:
            cache[shot[0]] = Image.open(ART / shot[0]).convert("RGB")
        over = overlay_for(i)
        for k in range(per):
            proc.stdin.write(frame(cache[shot[0]], shot, k, per, dust, over).tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise SystemExit("ffmpeg failed")
    wav.unlink()
    subprocess.run(["bash", str(ROOT / "keyframes.sh")], cwd=ROOT, check=True)
    print(ROOT / "video.mp4")


if __name__ == "__main__":
    main()
