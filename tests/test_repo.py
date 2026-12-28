import gzip
import unittest
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
HTML = DOCS / "index.html"
WASM_GZ = DOCS / "occt-import-js.wasm.gz"
OLD_MARK = "ig" + "nius"


class TestCNCCosting(unittest.TestCase):
    def test_rebranded_and_split_wasm(self):
        txt = HTML.read_text(encoding="utf-8")
        self.assertNotIn(OLD_MARK, txt.lower())
        self.assertIn("Muhammad Zeeshan", txt)
        self.assertIn("occt-import-js.wasm.gz", txt)
        self.assertIn("DecompressionStream", txt)
        self.assertLess(len(txt), 300_000, "HTML shell should stay slim (<300 KB) with external WASM")

    def test_wasm_gz_valid_module(self):
        self.assertTrue(WASM_GZ.exists(), "docs/occt-import-js.wasm.gz must exist")
        gz = WASM_GZ.read_bytes()
        self.assertEqual(gz[:2], b"\x1f\x8b", "Invalid gzip magic header")
        raw = gzip.decompress(gz)
        self.assertEqual(raw[:4], b"\x00asm", "Invalid WebAssembly magic header after gunzip")
        self.assertGreater(len(raw), 5_000_000, "Decompressed WASM binary looks truncated")


if __name__ == "__main__":
    unittest.main()
