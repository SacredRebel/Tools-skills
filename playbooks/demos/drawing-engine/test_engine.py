"""python test_engine.py  -- checks geometry against numbers worked out by hand from make_house.py."""
import json, os, tempfile, unittest
import ezdxf, trimesh
from shapely.ops import unary_union
import engine, make_house

def box(x0, y0, z0, x1, y1, z1):
    return make_house.block(x0, y0, z0, x1, y1, z1)

FRONT = dict(name="front", origin=[0, -5, 0], look=[0, 1, 0], up=[0, 0, 1], cut=False)
STD = {"default": {}, "objects": {}}

def length(drawing, name):
    return sum(l.length for l in drawing["lines"].get(name, []))

class Hidden(unittest.TestCase):
    def test_box_fully_behind_is_not_drawn(self):
        d = engine.draw_view([("Front", box(0, 0, 0, 4, 1, 4)), ("Back", box(1, 2, 1, 2, 3, 2))], FRONT, STD)
        self.assertAlmostEqual(length(d, "Front"), 16, places=3)
        self.assertEqual(length(d, "Back"), 0)

    def test_partly_behind_is_trimmed(self):
        d = engine.draw_view([("Front", box(0, 0, 0, 2, 1, 2)), ("Back", box(1, 2, 1, 3, 3, 3))], FRONT, STD)
        self.assertAlmostEqual(length(d, "Back"), 1 + 2 + 2 + 1, places=2)   # only the L outside the front box

class House(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.parts = engine.load(make_house.write(os.path.join(cls.tmp, "house.glb")))
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "standard.json"), encoding="utf-8") as fh:
            cls.std = json.load(fh)
        cls.views = {v["name"]: v for v in engine.auto_views(cls.parts)}

    def area(self, drawing, name):
        return sum(p.area for n, p in drawing["cuts"] if n == name)

    def test_names_and_check(self):
        self.assertEqual(sorted({n for n, _ in self.parts}), sorted(self.std["objects"]))
        self.assertEqual(engine.check(self.parts, self.std), [])

    def test_plan_cuts_the_wall_around_the_openings(self):
        d = engine.draw_view(self.parts, self.views["plan"], self.std)
        ring = 6 * 4 - 5.4 * 3.4
        openings = (1.2 + 1.2 + 1.0) * .3 + 1.6 * .3
        self.assertAlmostEqual(self.area(d, "Brick wall"), ring - openings, places=3)
        self.assertAlmostEqual(self.area(d, "Glazing"), 2 * 1.2 * .04 + 1.6 * .04, places=4)
        self.assertGreater(length(d, "Table"), 0)                     # seen below the cut
        self.assertEqual(length(d, "Roof"), 0)                        # above the cut: not drawn

    def test_elevation_hides_the_table(self):
        d = engine.draw_view(self.parts, self.views["elevation-south"], self.std)
        self.assertEqual(d["cuts"], [])
        visible = unary_union(d["lines"].get("Table", []))
        self.assertLess(visible.length, 2.0)                          # at most what shows through the door
        if not visible.is_empty:
            x0, _, x1, _ = visible.bounds
            self.assertAlmostEqual(x1 - x0, 1.0, delta=.02)

    def test_unknown_and_open_objects_are_reported(self):
        sheet = trimesh.Trimesh(vertices=[[0, 0, 0], [1, 0, 0], [0, 1, 0]], faces=[[0, 1, 2]])
        msgs = engine.check([("Mystery", sheet)], self.std)
        self.assertEqual(len(msgs), 2)

    def test_outputs_open_and_are_to_scale(self):
        out = os.path.join(self.tmp, "out")
        d = engine.draw_view(self.parts, self.views["section-AA"], self.std)
        os.makedirs(out, exist_ok=True)
        engine.write_svg(f"{out}/s.svg", d, self.std, 50)
        engine.write_dxf(f"{out}/s.dxf", d, self.std)
        doc = ezdxf.readfile(f"{out}/s.dxf")
        self.assertEqual(doc.audit().errors, [])
        self.assertTrue(doc.modelspace().query("HATCH"))
        with open(f"{out}/s.svg", encoding="utf-8") as fh:
            width_mm = float(fh.read().split('width="')[1].split("mm")[0])
        self.assertAlmostEqual(width_mm, 6.6 * 20 + 20, places=1)     # 6.6 m at 1:50 plus margins

if __name__ == "__main__":
    unittest.main()
