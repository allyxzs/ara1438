import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from nebula_catalog import core
from nebula_catalog.web import PAGE
from nebula_catalog.server import Handler
from http.server import ThreadingHTTPServer

ROOT = os.path.join(os.path.dirname(__file__), "..")

class Core(unittest.TestCase):
    def test_surface_brightness(self):
        self.assertAlmostEqual(core.surface_brightness(4.0, 85.0), 22.28, places=1)
    def test_limiting_mag_grows(self):
        self.assertLess(core.limiting_mag(50), core.limiting_mag(200))
    def test_query_filters(self):
        rows = core.query(max_mag=6.0, typ="emission")
        self.assertTrue(rows and all(r["type"] == "emission" and r["mag"] <= 6.0 for r in rows))
    def test_query_sorted_by_visibility(self):
        v = [r["visibility"] for r in core.query(max_mag=10.0)]
        self.assertEqual(v, sorted(v, reverse=True))
    def test_bad_type(self):
        with self.assertRaises(ValueError): core.query(typ="quasar")
    def test_size_class(self):
        self.assertEqual(core.size_class(120), "huge"); self.assertEqual(core.size_class(1.4), "compact")
    def test_demo_deterministic(self):
        self.assertEqual(core.demo(), core.demo())
    def test_grafico_deterministic(self):
        self.assertEqual(core.grafico_svg(), core.grafico_svg())
        self.assertIn("#f472b6", core.grafico_svg())
    def test_summary_empty(self):
        self.assertEqual(core.summary([])["count"], 0)

class I18n(unittest.TestCase):
    def keys(self, lang):
        block = PAGE.split(lang + ":{", 1)[1].split("\n}", 1)[0]
        return set(re.findall(r'"([a-z]+)":', block))
    def test_three_dicts_same_keys(self):
        self.assertEqual(self.keys("en"), self.keys("pt"))
        self.assertEqual(self.keys("en"), self.keys("es"))
        self.assertGreaterEqual(len(self.keys("en")), 15)
    def test_selector_and_storage(self):
        for s in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "ara1438-lang", "localStorage"):
            self.assertIn(s, PAGE)
    def test_readmes_exist_and_link(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            self.assertTrue(os.path.exists(os.path.join(ROOT, f)), f)
        en = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()  # noqa
        self.assertIn("README.pt-BR.md", en); self.assertIn("README.es.md", en)

class Api(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
    @classmethod
    def tearDownClass(cls): cls.srv.shutdown()
    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, r.read().decode()
    def test_health(self):
        code, body = self.get("/api/health"); d = json.loads(body)
        self.assertEqual(code, 200); self.assertEqual(d, {"ok": True, "agente": "ara1438", "porta": 14380})
    def test_page_and_demo(self):
        self.assertIn("Nebula Catalog", self.get("/")[1])
        self.assertGreater(json.loads(self.get("/api/demo")[1])["summary"]["count"], 0)
    def test_post_catalog(self):
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/catalog",
            data=json.dumps({"max_mag": 6.0, "type": "emission"}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            d = json.loads(r.read())
        self.assertTrue(all(o["type"] == "emission" for o in d["objects"]))

if __name__ == "__main__":
    unittest.main()
