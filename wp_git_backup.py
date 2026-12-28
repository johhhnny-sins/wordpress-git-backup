"""WordPress Git Backup: saves the text of a WordPress site as plain files, so Git shows what changed and when.

  wp_git_backup.py pull     site -> files in content/
  wp_git_backup.py diff     shows what changed on the site since the last pull; writes nothing

Settings (environment variables):
  WP_URL            https://example.com
  WP_USER           your WordPress user name
  WP_APP_PASSWORD   an application password: wp-admin -> Users -> Profile -> Application Passwords
Without the last two, only published content is saved, as visitors see it.

It only reads. Every request to the site is a GET.
"""
import argparse
import base64
import difflib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

# internal types: templates and the like are kept, uploads are saved only as a list
SKIP = {"attachment", "nav_menu_item", "wp_font_family", "wp_font_face"}
FIELDS = ("id", "type", "status", "slug", "date", "modified", "author", "parent", "menu_order", "template",
          "featured_media", "categories", "tags", "link")
LISTS = {"media": ("id", "slug", "source_url", "alt_text", "mime_type"), "categories": ("id", "name", "slug", "parent", "description"),
         "tags": ("id", "name", "slug", "description"), "menus": ("id", "name", "slug", "locations"),
         "menu-items": ("id", "title", "type", "object", "object_id", "url", "parent", "menu_order", "menus")}
PAUSE = 0.5   # seconds between requests, to be gentle with shared hosting


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise SystemExit(f"The site redirects to {newurl}. Put that address in WP_URL.")   # never send the password elsewhere


class Site:
    def __init__(self, url, user="", password=""):
        u = urllib.parse.urlsplit(url)
        if u.scheme not in ("http", "https") or not u.hostname:
            raise SystemExit("WP_URL must look like https://example.com")
        self.auth = bool(user and password)
        if self.auth and u.scheme != "https" and u.hostname not in ("localhost", "127.0.0.1"):
            raise SystemExit("WP_URL must start with https://, because the password is sent with every request.")
        self.base, self.pages = url.rstrip("/") + "/wp-json/", 1
        self.headers = {"User-Agent": "wp-git-backup", "Accept": "application/json"}
        if self.auth:
            self.headers["Authorization"] = "Basic " + base64.b64encode(f"{user}:{password}".encode()).decode()
        self.open = urllib.request.build_opener(NoRedirect).open

    def get(self, path, optional=False):
        time.sleep(PAUSE)
        try:
            with self.open(urllib.request.Request(self.base + path, headers=self.headers), timeout=60) as r:
                self.pages = int(r.headers.get("X-WP-TotalPages") or 1)
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if optional and e.code in (400, 401, 403, 404):
                return None
            hint = " Check WP_USER and WP_APP_PASSWORD; some hosts also remove the Authorization header." if e.code in (401, 403) else ""
            raise SystemExit(f"The site answered {e.code} to {path.split('?')[0]}.{hint}")
        except ValueError:
            raise SystemExit(f"The site did not answer with JSON to {path.split('?')[0]}. Is the REST API blocked?")
        except OSError as e:
            raise SystemExit(f"Cannot reach the site: {e}")

    def all(self, path, optional=False):
        ctx = "&context=edit" if self.auth else ""
        out, page = [], 1
        while True:
            part = self.get(f"{path}{'&' if '?' in path else '?'}per_page=100&page={page}&orderby=id&order=asc{ctx}", optional)
            if part is None:
                return None
            out += part
            if page >= self.pages:
                return out
            page += 1


def text(v):
    return (v.get("raw") if v.get("raw") is not None else v.get("rendered", "")) if isinstance(v, dict) else v


def lf(s):
    return s.replace("\r\n", "\n")


def safe(slug):
    return re.sub(r"[^\w-]+", "-", urllib.parse.unquote(slug or "")).strip("-")[:80] or "no-slug"


def as_file(o):
    """Settings as 'name: JSON value' lines, then the title, the excerpt and the content."""
    head = [f"{k}: {json.dumps(o[k], ensure_ascii=False)}" for k in FIELDS if o.get(k) not in (None, "", [], 0)]
    head.append(f"title: {json.dumps(text(o.get('title', '')), ensure_ascii=False)}")
    if o.get("excerpt") and text(o["excerpt"]):
        head.append(f"excerpt: {json.dumps(text(o['excerpt']), ensure_ascii=False)}")
    return "---\n" + "\n".join(head) + "\n---\n" + lf(text(o.get("content") or "") or "").rstrip("\n") + "\n"


def read_site(site):
    """{relative path: text}. Everything is read before anything is written, so an error cannot leave half a backup."""
    files = {}
    types = site.get("wp/v2/types" + ("?context=edit" if site.auth else ""))
    for name, t in sorted(types.items()):
        if name in SKIP:
            continue
        base = t.get("rest_base") or name
        if t.get("rest_namespace", "wp/v2") != "wp/v2" or not re.fullmatch(r"[\w-]+", base):
            continue
        items = site.all(f"wp/v2/{base}" + ("?status=publish,future,draft,pending,private" if site.auth else ""), optional=name not in ("post", "page"))
        for o in items or []:
            files[f"{base}/{safe(str(o['id']))}-{safe(o.get('slug'))}.html"] = as_file(o)
        if items:
            print(f"  {len(items):>5}  {base}")
    for name, fields in LISTS.items():
        items = site.all(f"wp/v2/{name}", optional=True)
        if items:
            rows = [{k: text(o[k]) for k in fields if k in o} for o in sorted(items, key=lambda o: o["id"])]
            files[f"{name}.json"] = json.dumps(rows, ensure_ascii=False, indent=1) + "\n"
            print(f"  {len(items):>5}  {name} (list)")
    return files


def saved(folder):
    return {p.relative_to(folder).as_posix(): p for p in folder.rglob("*") if p.is_file() and p.suffix in (".html", ".json")}


def pull(site, folder):
    marker = folder / ".wp-git-backup"
    if folder.exists() and any(folder.iterdir()) and not marker.exists():
        raise SystemExit(f"{folder} already has other files in it. Choose an empty folder with --folder.")
    new = read_site(site)
    old = saved(folder)
    folder.mkdir(parents=True, exist_ok=True)
    marker.write_text(site.base + "\n", encoding="utf-8")
    changed = 0
    for name, content in new.items():
        p = folder / name
        if name not in old or p.read_text(encoding="utf-8") != content:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8", newline="\n")
            changed += 1
    gone = [old[n] for n in old if n not in new]
    for p in gone:
        p.unlink()   # deleted on the site; Git keeps the older version
    print(f"Saved: {len(new)} files. New or changed: {changed}. Deleted on the site: {len(gone)}.")
    return 0


def diff(site, folder):
    new = read_site(site)
    old = {n: lf(p.read_text(encoding="utf-8")) for n, p in saved(folder).items()}
    names = [n for n in sorted(set(new) | set(old)) if new.get(n) != old.get(n)]
    for n in names:
        print(f"\n[{'NEW' if n not in old else 'DELETED' if n not in new else 'CHANGED'}] {n}")
        if n in old and n in new:
            print("\n".join(list(difflib.unified_diff(old[n].splitlines(), new[n].splitlines(), "saved", "site", lineterm="", n=1))[2:60]))
    print(f"\nDifferent: {len(names)} files. Nothing was written.")
    return 1 if names else 0


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("pull", "diff"))
    ap.add_argument("--folder", default="content", help='where the files go, default "content"')
    a = ap.parse_args(argv)
    env = os.environ
    if not env.get("WP_URL"):
        raise SystemExit("Set WP_URL first, for example https://example.com")
    site = Site(env["WP_URL"], env.get("WP_USER", ""), env.get("WP_APP_PASSWORD", ""))
    if not site.auth:
        print("No WP_USER and WP_APP_PASSWORD: only published content, without drafts and menus.")
    return (pull if a.command == "pull" else diff)(site, Path(a.folder))


if __name__ == "__main__":
    sys.exit(main())
