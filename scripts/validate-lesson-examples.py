"""Check the authored lesson snippets using only local data and model fixtures."""

import ast
import asyncio
import json
import os
from pathlib import Path
import queue
import re
import sqlite3
import sys
import tempfile
import threading
import time

import jwt
from fastapi import HTTPException
from fastapi.testclient import TestClient

DOCS = Path(__file__).resolve().parents[1] / "src/content/docs"


def examples(section):
    (lesson,) = DOCS.glob(f"*/{section}-*.mdx")
    return re.findall(r"```python\n(.*?)```", lesson.read_text(encoding="utf-8"), re.S)


def verify_todos(tmp):
    appdir = tmp / "app"
    appdir.mkdir()
    (appdir / "__init__.py").touch()
    for code in examples("09-03"):
        match = re.match(r"# backend/app/(\w+\.py)\n", code)
        if match:
            (appdir / match[1]).write_text(code, encoding="utf-8")
    assert len(list(appdir.glob("[a-z]*.py"))) == 6

    db = tmp / "todo.db"
    os.environ["DATABASE_URL"] = f"sqlite:///{db}"
    sys.path.insert(0, str(tmp))
    from app.db import engine
    from app.main import app

    # A hard-coded sqlite:///./app.db would ignore the deployment volume.
    assert str(engine.url) == os.environ["DATABASE_URL"]
    with TestClient(app) as client:
        assert db.exists()
        assert client.get("/api/health").json() == {"status": "ok"}
        assert client.post("/api/todos", json={"title": "x" * 201}).status_code == 422
        result = client.post(
            "/api/todos",
            json={"title": "검증", "memo": "첫 문장. 둘째 문장! 셋째 문장."},
        )
        assert result.status_code == 201
        url = f"/api/todos/{result.json()['id']}"
        assert len(client.get("/api/todos").json()) == 1
        assert client.patch(url + "/toggle").json()["done"] is True
        assert client.get(url).json()["done"] is True
        assert client.post(url + "/summary").json()["summary"] == "첫 문장. 둘째 문장!"
        deleted = client.delete(url)
        assert deleted.status_code == 204 and deleted.content == b""
        assert client.get(url).status_code == 404
        assert client.post("/api/todos/999/summary").status_code == 404
    engine.dispose()
    print(
        "PASS six-file Todo API: DATABASE_URL, lifespan, 422, CRUD, summary, empty 204, 404"
    )


def verify_sqlite(tmp):
    db = tmp / "wal.db"
    a = sqlite3.connect(db, timeout=0.02, isolation_level=None)
    b = sqlite3.connect(db, timeout=0.02, isolation_level=None)
    assert a.execute("pragma journal_mode=wal").fetchone()[0] == "wal"
    a.execute("create table x(v text)")
    a.execute("insert into x values (?)", ("old",))
    a.execute("begin")
    assert a.execute("select v from x").fetchone()[0] == "old"
    value = "quote'; DROP TABLE x; --"
    b.execute("begin immediate")
    b.execute("update x set v=?", (value,))
    b.execute("commit")
    assert a.execute("select v from x").fetchone()[0] == "old"
    a.execute("commit")
    assert a.execute("select v from x").fetchone()[0] == value
    a.execute("begin immediate")
    try:
        b.execute("begin immediate")
        raise AssertionError("two simultaneous writers succeeded")
    except sqlite3.OperationalError as error:
        assert "locked" in str(error)
    a.execute("rollback")
    a.close()
    b.close()
    print(
        "PASS SQLite WAL: reader snapshot, single writer, bound values",
        sqlite3.sqlite_version,
    )


def verify_stream_endpoint():
    demo = next(code for code in examples("07-03") if "async def token_stream(" in code)
    scope = {}
    exec(demo, scope)
    with TestClient(scope["app"]) as client:
        response = client.post("/generate", params={"prompt": "hello"})
        assert response.status_code == 200
        assert response.headers["content-type"].startswith("text/event-stream")
        events = response.text.strip().split("\n\n")
        assert events[-1] == "data: [DONE]"
        assert (
            "".join(json.loads(e.removeprefix("data: "))["token"] for e in events[:-1])
            == "안녕하세요!"
        )
    print("PASS FastAPI streaming endpoint: POST, media type, JSON tokens and DONE")


class FakeAsyncStreamer:
    def __init__(self, *args, **kwargs):
        self.loop = asyncio.get_running_loop()
        self.q = asyncio.Queue()

    def put(self, value):
        self.loop.call_soon_threadsafe(self.q.put_nowait, value)

    def __aiter__(self):
        return self

    async def __anext__(self):
        value = await self.q.get()
        if value is None:
            raise StopAsyncIteration
        return value


class Model:
    def generate(self, streamer, **kwargs):
        for value in ["한글", "\n줄", '"quote"']:
            time.sleep(0.025)
            streamer.put(value)
        streamer.put(None)


async def verify_streamer():
    # Extract only the generator so the model loader never runs.
    tree = ast.parse(examples("03-05")[0])
    fn = next(
        n
        for n in tree.body
        if isinstance(n, ast.AsyncFunctionDef) and n.name == "generate_tokens"
    )
    scope = {
        "AsyncTextIteratorStreamer": FakeAsyncStreamer,
        "tokenizer": lambda *a, **k: {},
        "model": Model(),
        "Thread": threading.Thread,
        "json": json,
    }
    exec(compile(ast.Module(body=[fn], type_ignores=[]), "lesson03-05", "exec"), scope)
    ticks = 0

    async def beat():
        nonlocal ticks
        for _ in range(15):
            await asyncio.sleep(0.005)
            ticks += 1

    task = asyncio.create_task(beat())
    out = [event async for event in scope["generate_tokens"]("prompt")]
    during = ticks
    await task
    assert during > 0 and out[-1] == "data: [DONE]\n\n"
    assert [json.loads(event[6:])["token"] for event in out[:-1]] == [
        "한글",
        "\n줄",
        '"quote"',
    ]

    # A synchronous iterator blocks the same heartbeat until generation finishes.
    ticks = 0
    q = queue.Queue()
    threading.Thread(target=Model().generate, args=(q,), daemon=True).start()
    task = asyncio.create_task(beat())
    while q.get() is not None:
        pass
    assert ticks == 0
    await task
    print(
        "PASS extracted SSE generator heartbeat ticks",
        during,
        "vs synchronous iterator 0",
    )


def verify_auth():
    auth = next(code for code in examples("07-05") if code.startswith("# auth.py"))
    os.environ["JWT_SECRET"] = "fixture-only-secret-with-at-least-32-bytes"
    minimal = next(code for code in examples("04-03") if "def verify_token(" in code)
    demo = {}
    exec(minimal, demo)
    payload = demo["verify_token"](demo["create_access_token"](42))
    assert payload["sub"] == "42"
    for claim in ("exp", "sub"):
        incomplete = payload.copy()
        del incomplete[claim]
        token = jwt.encode(incomplete, os.environ["JWT_SECRET"], algorithm="HS256")
        try:
            demo["verify_token"](token)
            raise AssertionError(f"accepted token without {claim}")
        except jwt.MissingRequiredClaimError as error:
            assert error.claim == claim

    scope = {}
    exec(auth, scope)
    hashed = scope["get_password_hash"]("fixture-password")
    assert hashed.startswith("$argon2id$")
    assert scope["verify_password"]("fixture-password", hashed)
    assert not scope["verify_password"]("wrong", hashed)
    token = scope["create_access_token"]({"sub": "alice"})
    claims = scope["decode_token"](token)
    assert claims["sub"] == "alice"
    missing_expiry = claims.copy()
    del missing_expiry["exp"]
    for bad in [
        claims | {"iss": "wrong"},
        claims | {"aud": "wrong"},
        claims | {"exp": 0},
        claims | {"sub": None},
        missing_expiry,
    ]:
        invalid = jwt.encode(bad, os.environ["JWT_SECRET"], algorithm="HS256")
        try:
            scope["decode_token"](invalid)
            raise AssertionError("invalid JWT accepted")
        except HTTPException as error:
            assert error.status_code == 401
    print("PASS JWT: Argon2id, passwords, issuer, audience, expiration and subject")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable validation checks.")
    with tempfile.TemporaryDirectory(prefix="web-lesson-") as directory:
        verify_todos(Path(directory))
        verify_sqlite(Path(directory))
    verify_stream_endpoint()
    asyncio.run(verify_streamer())
    verify_auth()
