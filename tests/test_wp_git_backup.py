"""Runs against a small pretend WordPress on localhost. py -B tests\\test_wp_git_backup.py"""
import io, json, os, sys, tempfile, threading, unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import wp_git_backup as w
w.PAUSE = 0
SITE = {}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        u = urlsplit(self.path); name = u.path.removeprefix("/wp-json/wp/v2/"); page = int(parse_qs(u.query).get("page", ["1"])[0])
        data = SITE.get(name)
        code = SITE.get("fail", {}).get(name, 200 if data is not None else 404)
        body = json.dumps(data if isinstance(data, dict) else (data or [])[(page - 1) * 2:page * 2]).encode()
        self.send_response(code)
        if code == 302: self.send_header("Location", "https://other.example/")
        if isinstance(data, list): self.send_header("X-WP-TotalPages", str(-(-len(data) // 2)))
        self.end_headers(); self.wfile.write(body)
    def do_POST(self): raise AssertionError("the tool must only read")
    do_PUT = do_DELETE = do_PATCH = do_POST


def item(i, slug, content, **k):
    return dict({"id": i, "slug": slug, "type": "page", "status": "publish", "title": {"raw": f"T{i}"}, "content": {"raw": content}}, **k)


class T(unittest.TestCase):
    def setUp(self):
        SITE.clear()
        SITE.update({"types": {"page": {"rest_base": "pages"}, "post": {"rest_base": "posts"}, "attachment": {"rest_base": "media"}, "secret": {"rest_base": "../x"}},
                     "pages": [item(1, "acasa", "<p>Bună</p>\r\n<p>2</p>"), item(2, "../../evil", "x", status="draft"), item(3, "写真", "y")],
                     "posts": [], "media": [{"id": 9, "slug": "a", "source_url": "u", "alt_text": "alt"}]})
        self.srv = HTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        os.environ.update(WP_URL=f"http://127.0.0.1:{self.srv.server_port}", WP_USER="u", WP_APP_PASSWORD="p")
        self.t = tempfile.TemporaryDirectory(); self.dir = Path(self.t.name, "content")

    def tearDown(self):
        self.srv.shutdown(); self.srv.server_close(); self.t.cleanup()

    def go(self, cmd):
        out = io.StringIO(); out.reconfigure = lambda **k: None
        with redirect_stdout(out):
            return w.main([cmd, "--folder", str(self.dir)]), out.getvalue()

    def test_pull_diff(self):
        self.assertEqual(self.go("pull")[0], 0)
        self.assertEqual(sorted(w.saved(self.dir)), ["media.json", "pages/1-acasa.html", "pages/2-evil.html", "pages/3-写真.html"])
        self.assertTrue((self.dir / "pages/1-acasa.html").read_text(encoding="utf-8").endswith("---\n<p>Bună</p>\n<p>2</p>\n"))
        self.assertEqual(self.go("diff")[0], 0)
        SITE["pages"][0]["content"]["raw"] = "<p>Changed</p>"; SITE["pages"].pop()
        code, out = self.go("diff")
        self.assertEqual(code, 1); self.assertIn("+<p>Changed</p>", out); self.assertIn("[DELETED] pages/3", out)
        self.assertTrue((self.dir / "pages/3-写真.html").exists())
        self.assertIn("New or changed: 1. Deleted on the site: 1", self.go("pull")[1])

    def test_error_keeps_the_old_backup(self):
        self.go("pull"); before = {n: p.read_bytes() for n, p in w.saved(self.dir).items()}
        SITE["fail"] = {"pages": 500}
        with self.assertRaises(SystemExit): self.go("pull")
        self.assertEqual(before, {n: p.read_bytes() for n, p in w.saved(self.dir).items()})

    def test_foreign_folder_http_and_redirect(self):
        self.dir.mkdir(); (self.dir / "mine.html").write_text("x")
        with self.assertRaises(SystemExit): self.go("pull")
        self.assertTrue((self.dir / "mine.html").exists())
        with self.assertRaises(SystemExit): w.Site("http://example.com", "u", "p")
        SITE["fail"] = {"types": 302}
        with self.assertRaises(SystemExit) as e: self.go("diff")
        self.assertIn("redirects", str(e.exception))


if __name__ == "__main__":
    unittest.main()
