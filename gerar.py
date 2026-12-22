from pathlib import Path
from PIL import Image
import imageio_ffmpeg as ff

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "previas"
STATES = "idle running-right running-left waving jumping failed waiting running review look1 look2".split()
COUNTS = [6, 8, 8, 4, 5, 8, 6, 6, 6, 8, 8]
SIZE = (192, 208)


def build():
    atlas = Image.new("RGBA", (1536, 2288))
    rows = []
    for r, (name, count) in enumerate(zip(STATES, COUNTS)):
        row = []
        for j in range(count):
            path = ROOT / "frames" / name / f"{j:02}.png"
            with Image.open(path) as src:
                frame = src.convert("RGBA")
            if frame.size != SIZE or not frame.getbbox():
                raise ValueError(f"Quadro vazio ou tamanho incorreto em {path}")
            atlas.paste(frame, (192*j, 208*r))
            bg = Image.new("RGB", SIZE, "#eaeafa")
            bg.paste(frame, mask=frame)
            row.append(bg)
        rows.append(row)
    current = ROOT / "Nox.png"
    same = False
    if current.exists():
        with Image.open(current) as saved:
            same = saved.size == atlas.size and saved.convert("RGBA").tobytes() == atlas.tobytes()
    if not same:
        atlas.save(current)
    atlas.crop((0, 0, 1536, 1872)).save(ROOT / "Nox-web.png")
    return rows


def gif(name, frames, timing):
    frames[0].save(OUT / (name + ".gif"), save_all=True, append_images=frames[1:],
                   duration=timing, loop=0)


def main():
    OUT.mkdir(exist_ok=True)
    rows = build()
    frames, delays = [], []
    for r in [0, 3, 5, 1, 2, 4, 6, 7, 8, 9, 10]:
        timing = [100 if r in (1, 2, 4) else 180] * len(rows[r])
        if r == 0:
            timing = [600, 240, 100, 150, 230, 260]
        if r == 5:
            timing = [180, 140, 350, 140, 220, 140, 140, 350]
        gif(STATES[r], rows[r], timing)
        frames.extend(rows[r])
        delays.extend(timing)
    gif("Nox", frames, delays)
    gif("salto", rows[0]+rows[4]+rows[0], 130)
    gif("olhar", rows[9]+rows[10], 150)
    video = ff.write_frames(str(OUT / "Nox.mp4"), SIZE, fps=100, quality=9)
    next(video)
    try:
        for frame, delay in zip(frames, delays):
            for _ in range(delay // 10):
                video.send(frame.tobytes())
    finally:
        video.close()


if __name__ == "__main__":
    main()

