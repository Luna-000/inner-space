"""Local site server. Saving the author screen rewrites story.js and publishes it."""
import json
import os
import re
import subprocess
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER = "/* 作品のことば。どの端末でも、ここの文章がそのまま出る。一行が、一回分の独白。 */\n"


def clean_lines(lines):
    if not isinstance(lines, list):
        raise ValueError("文章の形が違います")
    return [str(line).strip() for line in lines if str(line).strip()]


def normalize(data):
    if not isinstance(data, dict):
        raise ValueError("文章の形が違います")
    items = {}
    raw_items = data.get("items")
    if not isinstance(raw_items, dict):
        raise ValueError("文章の形が違います")
    for key, item in raw_items.items():
        if not isinstance(item, dict):
            raise ValueError("文章の形が違います")
        items[str(key)] = {
            "name": str(item.get("name", "")).strip(),
            "lines": clean_lines(item.get("lines", [])),
        }
    watching = {}
    touched = {}
    for bucket, target in (("watching", watching), ("touched", touched)):
        raw = data.get(bucket)
        if not isinstance(raw, dict):
            raise ValueError("文章の形が違います")
        for key, lines in raw.items():
            target[str(key)] = clean_lines(lines)
    title = str(data.get("title") or "内側の部屋").strip() or "内側の部屋"
    self_name = str(data.get("selfName") or "わたし").strip() or "わたし"
    character = str(data.get("characterName") or "くろくろ").strip() or "くろくろ"
    return {
        "title": title,
        "selfName": self_name,
        "characterName": character,
        "autoSpeech": data.get("autoSpeech") is not False,
        "items": items,
        "watching": watching,
        "touched": touched,
    }


def load_story():
    path = json.dumps(str(ROOT / "story.js"))
    script = (
        "const fs = require('fs');"
        "const vm = require('vm');"
        "const window = {};"
        f"vm.runInNewContext(fs.readFileSync({path}, 'utf8'), {{ window }});"
        "process.stdout.write(JSON.stringify(window.STORY));"
    )
    result = subprocess.run(
        ["node", "-e", script],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if result.returncode != 0:
        detail = (result.stderr or "story.js を読めません").strip()
        raise RuntimeError(detail)
    return json.loads(result.stdout)


def emit(data):
    body = json.dumps(data, ensure_ascii=False, indent=2)
    return HEADER + "window.STORY = " + body + ";\n"


def run(args):
    result = subprocess.run(
        args,
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "失敗しました").strip()
        raise RuntimeError(detail)
    return result.stdout


def bump_story_query():
    path = ROOT / "index.html"
    html = path.read_text(encoding="utf-8")

    def repl(match):
        return f"story.js?v={int(match.group(1)) + 1}"

    updated, count = re.subn(r"story\.js\?v=(\d+)", repl, html, count=1)
    if count != 1:
        raise RuntimeError("story.js の版が見つかりません")
    path.write_text(updated, encoding="utf-8")


def save_story(data):
    login = run(["gh", "api", "user", "--jq", ".login"]).strip()
    if login != "Luna-000":
        raise RuntimeError("GitHub のアカウントが Luna-000 ではありません")
    nxt = normalize(data)
    current = normalize(load_story())
    if nxt == current:
        return {"ok": True, "unchanged": True, "published": False}
    (ROOT / "story.js").write_text(emit(nxt), encoding="utf-8")
    bump_story_query()
    run(["git", "add", "story.js", "index.html"])
    run(["git", "commit", "-m", "Update the shared monologue."])
    run(["git", "push", "origin", "HEAD"])
    return {"ok": True, "unchanged": False, "published": True}


class Handler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path.split("?", 1)[0] != "/author-save":
            self.send_error(404)
            return
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0 or length > 1_000_000:
            self.respond(400, {"ok": False, "error": "文章を受け取れませんでした"})
            return
        try:
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            self.respond(200, save_story(data))
        except Exception as error:
            self.respond(500, {"ok": False, "error": str(error)})

    def respond(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    os.chdir(ROOT)
    server = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    server.serve_forever()
