"""A laser-cut zero retains its counter without an interior slash cut."""
import json
from pathlib import Path
import sys
import unittest
import ezdxf
from ezdxf.path import make_path
from shapely.geometry import LineString, box

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import generate_laserfont2 as font


class PlainZeroTests(unittest.TestCase):
    def test_zero_has_two_open_bowl_halves_and_no_interior_cut(self):
        for mode, filename in [('bezier', 'glyphs-v2.json'), ('polyline', 'glyphs-v2-polyline.json')]:
            with self.subTest(mode=mode):
                glyphs = json.loads((ROOT / filename).read_text())['glyphs']
                doc = font.new_drawing()
                add = font.add_text if mode == 'bezier' else font.add_poly_text
                entities = add(doc.modelspace(), glyphs, '0', height=20)
                self.assertEqual(len(entities), 2)
                interior = box(2.8, 4.8, 7.1, 15.2)
                for entity in entities:
                    points = list(make_path(entity).flattening(.001))
                    stroke = LineString([(p.x, p.y) for p in points])
                    self.assertFalse(stroke.is_ring)
                    self.assertFalse(stroke.intersects(interior))
                a, b = [list(make_path(e).flattening(.001)) for e in entities]
                self.assertAlmostEqual(a[-1].distance(b[0]), 3, places=6)
                self.assertAlmostEqual(b[-1].distance(a[0]), 3, places=6)


if __name__ == '__main__':
    unittest.main()
