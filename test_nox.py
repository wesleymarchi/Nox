import unittest
from PIL import Image
from gerar import ROOT, SIZE, STATES, COUNTS


class TestNox(unittest.TestCase):
    def test_atlas(self):
        self.assertEqual(len(STATES), 11)
        self.assertEqual(sum(COUNTS), 73)
        w, h = SIZE
        with Image.open(ROOT / "Nox.png") as atlas:
            self.assertEqual(atlas.size, (1536, 2288))
            self.assertEqual(atlas.mode, "RGBA")
            for r, (state, count) in enumerate(zip(STATES, COUNTS, strict=True)):
                folder = ROOT / "frames" / state
                self.assertEqual(len(list(folder.glob("*.png"))), count)
                for i in range(8):
                    cell = atlas.crop((w*i, h*r, w*(i+1), h*(r+1)))
                    if i >= count:
                        self.assertIsNone(cell.getbbox())
                        continue
                    with Image.open(folder / f"{i:02}.png") as frame:
                        self.assertEqual(frame.size, SIZE)
                        self.assertTrue(frame.getbbox())
                        self.assertTrue(cell.tobytes() == frame.convert("RGBA").tobytes(), (state, i))

    def test_web(self):
        with Image.open(ROOT / "Nox.png") as atlas, Image.open(ROOT / "Nox-web.png") as web:
            self.assertEqual(web.size, (1536, 1872))
            self.assertEqual(web.mode, "RGBA")
            self.assertTrue(web.tobytes() == atlas.crop((0, 0, 1536, 1872)).tobytes())

    def test_previews(self):
        for name, count in zip(STATES + ["Nox"], COUNTS + [73], strict=True):
            with Image.open(ROOT / "previas" / (name + ".gif")) as gif:
                self.assertEqual(gif.n_frames, count, name)
                self.assertEqual(gif.info["loop"], 0)


if __name__ == "__main__":
    unittest.main()
